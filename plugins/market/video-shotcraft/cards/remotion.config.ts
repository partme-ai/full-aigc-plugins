import { Config } from '@remotion/cli/config';
import { homedir } from 'node:os';
import { join } from 'node:path';

const runtimeModules =
  process.env.SHOTCRAFT_RUNTIME_MODULES ||
  join(homedir(), '.partme', 'shotcraft-runtime', 'node_modules');

Config.overrideWebpackConfig((currentConfiguration) => {
  return {
    ...currentConfiguration,
    resolve: {
      ...currentConfiguration.resolve,
      modules: [
        ...(currentConfiguration.resolve?.modules ?? ['node_modules']),
        runtimeModules,
      ],
    },
  };
});
