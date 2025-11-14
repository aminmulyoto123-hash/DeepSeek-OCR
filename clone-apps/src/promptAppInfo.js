const inquirer = require('inquirer');

async function promptAppInfo(repoArg, options) {
  const questions = [];

  if (!repoArg) {
    questions.push({
      type: 'input',
      name: 'repository',
      message: 'Masukkan URL repository template:',
      validate: (input) => input ? true : 'Repository wajib diisi',
    });
  }

  if (!options.name) {
    questions.push({
      type: 'input',
      name: 'name',
      message: 'Masukkan nama aplikasi baru:',
      validate: (input) => input ? true : 'Nama aplikasi wajib diisi',
    });
  }

  if (!options.destination) {
    questions.push({
      type: 'input',
      name: 'destination',
      message: 'Masukkan path tujuan cloning:',
      default: '.',
    });
  }

  if (!options.branch) {
    questions.push({
      type: 'input',
      name: 'branch',
      message: 'Masukkan nama branch (opsional):',
    });
  }

  const answers = questions.length > 0 ? await inquirer.prompt(questions) : {};

  return {
    repository: repoArg || answers.repository,
    name: options.name || answers.name,
    destination: options.destination || answers.destination || '.',
    branch: options.branch || answers.branch,
  };
}

module.exports = { promptAppInfo };
