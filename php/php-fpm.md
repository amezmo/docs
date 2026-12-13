# PHP-FPM Workers

FastCGI Process Manager (FPM) runs your PHP code for web requests. Nginx hands
each PHP request to an FPM worker, and a worker handles one request at a time.
The number of workers is therefore the number of PHP requests your application
can run at the same moment.

## How Many Workers You Have

Your instance type sets the number of workers. The Overview tab, under
Application details, shows it as **PHP-FPM workers**.

The count is fixed. Amezmo starts every worker when the environment starts and
keeps them running, so there is no warm-up when traffic arrives and no pool
size for you to tune.

Each worker also has a memory limit. It is a PHP setting, covered in
[PHP settings](settings.md#memory).

## When Every Worker Is Busy

A request that arrives while all workers are busy waits for one to finish. A
short wait is invisible. A long one shows up as slow pages, and then as
gateway errors once requests wait too long.

Static files don't use a worker. Nginx serves them directly, so images, CSS,
and JavaScript keep loading while PHP is busy.

## Getting More from Your Workers

Slow requests are what use workers up. A request that takes five seconds holds
a worker fifty times longer than one that takes 100 milliseconds.

- Find the slow requests first. Time them in your application logs, which
  you can read on the [Logs](../logs/index.md) tab, or with an APM tool.
- Move slow work out of the request. Send email, call third-party APIs, and
  build reports from a queue that a [worker](../workers/index.md) processes.
- Cache whole pages. A page served from the
  [cache](../caching/index.md) never reaches PHP.
- Move to a larger instance type. See
  [Scaling](../instances/scaling.md).

## FPM Workers and Queue Workers

The worker processes on this page are not the long-running
[workers](../workers/index.md) you define for queues. Those run on the
[PHP command line](command-line.md), not under FPM.

## See Also

- [PHP troubleshooting](troubleshooting.md#a-request-times-out)
