const { existsSync, mkdirSync } = require('fs');
const { join } = require('path');
const chalk = require('chalk');
const { execa } = require('execa');

async function cloneRepository({ repository, name, destination, branch }) {
  if (!repository) {
    throw new Error('Repository template wajib diisi');
  }

  const targetDir = join(destination, name);

  if (existsSync(targetDir)) {
    throw new Error(`Folder tujuan sudah ada: ${targetDir}`);
  }

  if (!existsSync(destination)) {
    mkdirSync(destination, { recursive: true });
  }

  const cloneArgs = ['clone', repository, targetDir];

  if (branch) {
    cloneArgs.splice(1, 0, '--branch', branch);
  }

  console.log(chalk.cyan('Mengkloning repository...'));
  await execa('git', cloneArgs, { stdio: 'inherit' });

  console.log(chalk.green(`Repository berhasil dikloning ke ${targetDir}`));
}

module.exports = { cloneRepository };
