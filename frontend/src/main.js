import { app, BrowserWindow } from 'electron';
import path from 'node:path';
import started from 'electron-squirrel-startup';

// Handle creating/removing shortcuts on Windows when installing/uninstalling.
if (started) {
  app.quit();
}

const createWindow = () => {
  // Create the browser window.
  const mainWindow = new BrowserWindow({
    width: 800,
    height: 600,
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
    },
  });

  // and load the index.html of the app.
  if (MAIN_WINDOW_VITE_DEV_SERVER_URL) {
    mainWindow.loadURL(MAIN_WINDOW_VITE_DEV_SERVER_URL);
  } else {
    mainWindow.loadFile(path.join(__dirname, `../renderer/${MAIN_WINDOW_VITE_NAME}/index.html`));
  }

  // Open the DevTools.
  mainWindow.webContents.openDevTools();
};

// This method will be called when Electron has finished
// initialization and is ready to create browser windows.
// Some APIs can only be used after this event occurs.
app.whenReady().then(() => {
  createWindow();

  // On OS X it's common to re-create a window in the app when the
  // dock icon is clicked and there are no other windows open.
  app.on('activate', () => {
    if (BrowserWindow.getAllWindows().length === 0) {
      createWindow();
    }
  });
});

// Quit when all windows are closed, except on macOS. There, it's common
// for applications and their menu bar to stay active until the user quits
// explicitly with Cmd + Q.
app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') {
    app.quit();
  }
});

// In this file you can include the rest of your app's specific main process
// code. You can also put them in separate files and import them here.


document.addEventListener('DOMContentLoaded', function() {
    document.getElementById('btn-novas-atualizacoes').onclick = function() {
        document.getElementById('tela-principal').style.display = 'none';
        document.getElementById('tela-upgrade').style.display = 'block';
    };

    window.voltarTela = function() {
        document.getElementById('tela-upgrade').style.display = 'none';
        document.getElementById('tela-principal').style.display = 'block';
    };
});

// Tela de editar foto de perfil //
const input = document.getElementById('inputFoto');
const visualizacao = document.getElementById('fotoVisualizacao');
const iconePlaceholder = document.querySelector('.icone-usuario-placeholder');

input.addEventListener('change', function(e) {
  if (e.target.files && e.target.files[0]) {
    const reader = new FileReader();

    reader.onload = function(event) {
      // 1. Esconde o ícone de placeholder
      if (iconePlaceholder) {
        iconePlaceholder.style.display = 'none';
      }
      // 2. Define a imagem lida como background da div de visualização
      visualizacao.style.backgroundImage = `url(${event.target.result})`;
    };

    // Lê o arquivo como uma URL de dados (base64)
    reader.readAsDataURL(e.target.files[0]);
  }
});