# Linux Commands

Small, reusable Linux / Ubuntu snippets.

## Fix wrong USB loading times (Ubuntu)

```bash
echo vm.dirty_bytes=15000000 | sudo tee -a /etc/sysctl.conf
```

## Add RAR support to the default Archive Manager

```bash
sudo apt-get install rar
```

## Install Python from source

```bash
sudo apt-get install libssl-dev openssl
wget https://www.python.org/ftp/python/{version}/Python-{version}.tgz
tar xzvf Python-3.5.0.tgz
cd Python-3.5.0
./configure
make
sudo make install
```

Check whether Python is installed with `python3.5`. If it is not on your `PATH`, symlink it:

```bash
sudo ln -fs /opt/Python-3.5.0/Python /usr/bin/python3.5
```
