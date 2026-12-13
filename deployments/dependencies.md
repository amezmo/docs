# Installing Composer/NPM Dependencies

If you don't commit your ``vendor`` or ``node_modules`` directory to source
control, install your dependencies during each deployment. This page shows how
to do it from a [deployment hook](hooks/index.md), which gives you control
over the commands. [Composer](../php/composer.md#composer-on-deploy) covers
the other option, where the deployment runs the Composer install for you.

## Using Hooks to Install Dependencies

Put the install commands in the [after.pull](hooks/after-pull.md) hook.
[Hook files](hooks/index.md#hook-files) shows where the file goes in your
repository.

{title=".amezmo/after.pull"}
```bash
#!/bin/bash
# .amezmo/after.pull

# Stop at the first command that fails.
set -e

echo "Running after.pull for release ${RELEASE_NUMBER}"

composer \
    --no-ansi \
    --no-interaction \
    --optimize-autoloader \
    --no-progress \
    --no-dev \
    --profile \
    install

# Uncomment if using Laravel
# php artisan migrate --no-interaction --no-ansi --force

if [ -f "package.json" ]; then
    NODE_ENV=production npm \
        --no-audit \
        --no-optional \
        --only=prod \
        --no-progress install
fi
```

Keep every command non-interactive, as the flags in the script do. Nobody can
answer a prompt during a deployment, so a command that waits for input makes
the deployment fail.

For the details behind the script:

- ``RELEASE_NUMBER`` is one of the
  [environment variables](hooks/index.md#environment-variables) a hook
  receives.
- A hook has an execution [limit](hooks/index.md#limits).
- [Composer](../php/composer.md) covers the Composer release on your instance
  and the advice on ``composer.lock``.
- [NPM](../npm/index.md) covers what is installed, and links to the page on
  how Amezmo keeps ``node_modules`` between deployments.

## Resources

- [Example project](https://github.com/amezmo/demo.amezmo.com) provides advanced examples of deployment hooks
