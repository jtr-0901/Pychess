import urllib.request, json, ssl, time, zipfile, io, os

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = 'https://api.github.com/repos/jtr-0901/Pychess/actions/runs'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})

print("Waiting for APK build to finish on GitHub Actions. This usually takes 10-15 minutes...")

while True:
    try:
        response = urllib.request.urlopen(req, context=ctx)
        data = json.loads(response.read().decode('utf-8'))
        runs = data.get('workflow_runs', [])
        if runs:
            run = runs[0]
            status = run.get('status')
            conclusion = run.get('conclusion')
            print(f"Current status: {status} ...")
            if status == 'completed':
                if conclusion == 'success':
                    print("Build successful! Downloading APK...")
                    download_url = "https://nightly.link/jtr-0901/Pychess/workflows/buildozer/master/package.zip"
                    req_dl = urllib.request.Request(download_url, headers={'User-Agent': 'Mozilla/5.0'})
                    res_dl = urllib.request.urlopen(req_dl, context=ctx)
                    with zipfile.ZipFile(io.BytesIO(res_dl.read())) as z:
                        z.extractall("bin/")
                    print("APK downloaded successfully to the bin/ directory!")
                else:
                    print(f"Build failed with conclusion: {conclusion}")
                break
        else:
            print('No runs found yet.')
    except Exception as e:
        print(f"Error checking status: {e}")
    
    time.sleep(60)
