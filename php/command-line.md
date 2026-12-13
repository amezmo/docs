# PHP on the Command Line

The ``php`` command on your instance runs the environment's
[PHP version](versions.md).

## Where It Runs

Everything that isn't a web request uses the command line:

- Commands you type over [SSH](../instances/ssh.md).
- [Deployment hooks](../deployments/hooks/index.md), including any
  ``php artisan`` or ``composer`` command a hook runs.
- [Cron entries](../cron/index.md), such as ``php artisan schedule:run``.
- [Workers](../workers/index.md), such as a Laravel queue worker.

A long-running worker keeps the PHP version it started with until it
restarts. For what a version change restarts, see
[Changing the version](versions.md#changing-the-version). Before you change
it, see [Upgrading PHP](upgrading.md).

## Inspecting Your Instance

These commands are the source of truth for what an environment runs. Use them
before you rely on a version, an extension, or a setting.

{title="Inspect PHP over SSH"}
```bash
$ php -v
$ php -m
$ php --ini
$ php -i
$ composer --version
```

Command                  | Shows
-------------------------|------
``php -v``               | The exact PHP release, including the patch number
``php -m``               | Every loaded [extension](extensions.md)
``php --ini``            | The configuration files PHP loaded
``php -i``               | Every setting and its value
``composer --version``   | The installed [Composer](composer.md) release

To look up one setting or one extension, filter the output:

{title="Check a single setting or extension"}
```bash
$ php -i | grep memory_limit
$ php -m | grep -i redis
$ php --ri redis
```

## Command Line and Web Requests Differ

The command line and [PHP-FPM](php-fpm.md) load separate configuration, so a
value you read with ``php -i`` describes the command line only. Limits that
protect web requests are not the limits your scripts run under.

On the command line:

- ``max_execution_time`` is ``0``, so a script runs until it finishes. That is
  what a queue worker or a long import needs.
- ``memory_limit`` is ``-1``, so PHP sets no limit of its own. The memory of
  your instance type is the real ceiling, and the system stops a script that
  exceeds it.
- ``date.timezone`` is ``UTC``.
- ``display_errors`` is off and ``log_errors`` is on, so errors go to the
  standard error stream. The [cron](../cron/index.md) and
  [workers](../workers/index.md) sections say where each keeps its output.

For the values a web request runs under, and how to read them, see
[PHP settings](settings.md). If a script fails, see
[PHP troubleshooting](troubleshooting.md).
