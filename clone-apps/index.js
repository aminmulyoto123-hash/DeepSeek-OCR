#!/usr/bin/env node

const { Command } = require('commander');
const { cloneRepository } = require('./src/cloneRepository');
const { promptAppInfo } = require('./src/promptAppInfo');

const program = new Command();

program
  .name('clone-apps')
  .description('CLI untuk mengkloning template aplikasi dan menyesuaikannya')
  .argument('[repo]', 'URL repository template')
  .option('-n, --name <name>', 'Nama aplikasi baru')
  .option('-d, --destination <path>', 'Path tujuan cloning', '.')
  .option('-b, --branch <branch>', 'Branch repo yang akan dikloning')
  .action(async (repoArg, options) => {
    try {
      const answers = await promptAppInfo(repoArg, options);
      await cloneRepository(answers);
    } catch (err) {
      console.error('Terjadi kesalahan:', err.message);
      process.exit(1);
    }
  });

program.parseAsync(process.argv);
