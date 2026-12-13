# PHP Troubleshooting

This page shows the PHP errors you are most likely to meet on an instance and
what to change for each. Each section links to the page that documents the
limit or the behavior behind the error.

## Allowed Memory Size Exhausted

```console
PHP Fatal error:  Allowed memory size of ... bytes exhausted
```

A web request went over ``memory_limit``. [PHP settings](settings.md#memory)
explains what the limit applies to and where its value comes from.

- Lower the memory the request needs. Read large result sets in chunks,
  stream files instead of loading them whole, and paginate.
- Move the work to a [worker](../workers/index.md) or a
  [cron entry](../cron/index.md), which run under the
  [command line's limits](command-line.md#command-line-and-web-requests-differ).
- Move to a larger instance type. See [Scaling](../instances/scaling.md).

## An Upload Fails

A request that is too large fails in one of two ways. Nginx rejects it with
"413 Request Entity Too Large", or PHP discards the request body, so
``$_POST`` and ``$_FILES`` both arrive empty, and logs this warning:

```console
PHP Warning:  POST Content-Length of ... bytes exceeds the limit of ... bytes
```

[PHP settings](settings.md#uploads-and-form-input) explains what the upload
limit covers and where its value comes from.

If a large form loses fields instead, the request went over
``max_input_vars``. PHP drops the extra fields and logs this warning:

```console
PHP Warning:  Unknown: Input variables exceeded ...
```

The warnings are in the server logs on the [Logs](../logs/index.md) tab.

## A Request Times Out

A slow request ends in one of two ways. PHP stops it at
``max_execution_time``:

```console
PHP Fatal error:  Maximum execution time of ... seconds exceeded
```

Or the visitor sees a gateway error first.
[PHP settings](settings.md#execution-time) explains both limits.

In both cases the fix is to take the slow work out of the request and run it
from a [worker](../workers/index.md) or a [cron entry](../cron/index.md).

Gateway errors on requests that are normally fast point to something else.
See [When every worker is busy](php-fpm.md#when-every-worker-is-busy).

## A Missing Extension

```console
PHP Fatal error:  Uncaught Error: Call to undefined function imagecreatetruecolor()
```

```console
PHP Fatal error:  Uncaught Error: Class "Memcached" not found
```

The code calls an extension that isn't loaded. [Extensions](extensions.md)
lists what is installed, how to check an environment, and how to ask for an
extension that is missing.

- Check the exact name against the installed list. A similar name can be a
  different extension.
- If the error started after a PHP version change, compare the extensions on
  the two versions.

## Composer Fails During a Deployment

The deployment output shows Composer's own message. The sections below cover
the common ones.
[Automatic Composer package management](../deployments/automatic-composer-installs.md)
has the command the deployment runs.

### A Package Doesn't Support the PHP Version

```console
Your lock file does not contain a compatible set of packages.
  - acme/billing 4.2.0 requires php ^8.3 -> your php version (8.1.30) does
    not satisfy that requirement.
```

Change the environment to a version the package supports, or install a
release of the package that supports your version. See
[Upgrading PHP](upgrading.md).

### A Package Needs an Extension

```console
  - acme/reports 2.0.1 requires ext-mongodb * -> it is missing from your
    system.
```

Treat it like [a missing extension](#a-missing-extension).

### A Package Needs a Newer Composer

```console
  - acme/installer 1.4.0 requires composer-plugin-api ^2.6 -> found
    composer-plugin-api[...] but it does not match the constraint.
```

Use a release of the package that supports the Composer release on your
instance. See [Composer](composer.md).

### Composer Runs out of Memory

```console
composer install terminated due to OOM
```

The instance ran out of memory during the install. A common cause is a
missing ``composer.lock``, which makes Composer resolve every dependency
during the deployment. See
[Composer on deploy](composer.md#composer-on-deploy).

## The Wrong PHP Version

If ``php -v`` doesn't show what you expect, check that you connected to the
environment you meant to, and that you changed the version on that
environment. [PHP versions](versions.md) explains how a version is scoped.
