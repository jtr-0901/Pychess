import urllib.request, json, ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = 'https://api.github.com/repos/jtr-0901/Pychess/actions/runs'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    response = urllib.request.urlopen(req, context=ctx)
    data = json.loads(response.read().decode('utf-8'))
    runs = data.get('workflow_runs', [])
    if runs:
        run = runs[0]
        print(f"Latest run status: {run.get('status')}, Conclusion: {run.get('conclusion')}")
        jobs_url = run['jobs_url']
        jobs_req = urllib.request.Request(jobs_url, headers={'User-Agent': 'Mozilla/5.0'})
        jobs_res = urllib.request.urlopen(jobs_req, context=ctx)
        jobs_data = json.loads(jobs_res.read().decode('utf-8'))
        
        for job in jobs_data.get('jobs', []):
            print(f"Job: {job['name']} - Status: {job['status']} - Conclusion: {job.get('conclusion')}")
            if job.get('status') == 'in_progress':
                for step in job.get('steps', []):
                    if step.get('status') == 'in_progress':
                        print(f"  Currently running step: {step['name']}")
    else:
        print('No runs found.')
except Exception as e:
    print(f"Error: {e}")
