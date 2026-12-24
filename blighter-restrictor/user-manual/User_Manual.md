<!--
User_Manual.md - the Blighter Restrictor user manual. THIS IS THE FILE TO EDIT.
The web page (index.html in this folder) is made from it. After editing, run
from the website's top folder:   python3 tools/build_manual.py
Pictures: put the file in assets/img/ and use just its name here.
-->

# Blighter Restrictor (Free Version)

*Helping to keep children safe & focused*

<img title="Blighter Restrictor Web Filter" src="Blocked_V1.4.7.webp" alt="Blighter Restrictor Web Filter Page" width=500>

# What is it?

Blighter Restrictor is a 2 component application to help parents and guardians monitor and control the Internet access of their children. It will:

- See what they are accessing

- Choose websites they should not visit & block them

- Schedule times when they cannot logon

- Logout or shutdown their PC remotely and issue warnings.

# How does it work?

You install the parent application on your PC and the child application on the child’s PC. The parent app is your control interface. On the child’s system a proxy (Squid) is installed between your child and the Internet that reports to you. You can set filters via this proxy. The child’s system has a firewall and this is used in conjunction with the proxy to prevent bypassing the control. Communication between parent and child systems uses SSH.

Effectively you tell the child’s system what it can or cannot access and when. If you see a dubious website in the activity log you can right click on it and add it to the list of blocked sites.

It operates cross system. i.e., whatever combination of Ubuntu 26.04 or Windows 10/11 you have between yourself and your children.

#### Limitations

There are limits to the capability you should be aware of:

- It is only available for Windows 10/11 and Ubuntu 26.04 operating systems at the time of writing. It may work on other Ubuntu or indeed other Debian based systems but it has not been tested.

- If you share a system with your child the free version won’t work well for the obvious reason; the child can’t be using it at the same time as you unless you are working together and then it’s unnecessary.

- If you have given your child administrator rights, they may find a way around the controls or even lock the system if they are clumsy trying to subvert it. You can downgrade them to a standard user.

- The child’s system must be running and attached to your network when you make changes to their access.

- It is intended for use on your home network only. However, controls you set will still be in effect if your child attaches to a school or public network but you will not be able to see or change anything until they are home.

#### Security
There isn't a great deal of security. This app is designed for use on a safe home network. Do not use on open networks. It uses SSH which is relatively secure to make the connection between parent & child but does not require 2 factor authentication. However, we recommend a good obscure password as your child may use their system (laptop?) away from home. Note that should they do this, whatever restrictions you applied will still be in place and removing them from a different network will not be straight forward if even possible.

If your child is allowed to use an admin account they can subvert or uninstall Blighter Restrictor.

#### Pro Version

A “Pro” version is in development that will lift some of the limitations and provide additional capability. This will be chargeable but attractively priced so you may want to look out for it.

# Installation

## Overview & Installation Brief

You can download all the component apps from [https://software.sumtrol.uk/blighter-restrictor/](https://software.sumtrol.uk/blighter-restrictor/). The Windows parent app is also available from [Microsoft Store](https://apps.microsoft.com/detail/9p8w64wnmh63). The child app is not in the Store, so always download that from the website.

It is recommended that you install the parent application first. This isn’t a show stopper but it ensures you are ready to control the child’s system as soon as you have installed that.

Before installing on the child’s system, it is recommended that your child has a standard account, not one with administrator privileges. If you don’t know how to do this, simply ask your favourite AI or use a normal web search.

From the child’s system, download the child app component from [https://software.sumtrol.uk/blighter-restrictor/](https://software.sumtrol.uk/blighter-restrictor/) and install. Or you can of course download it on another system and transfer it.

Answer the questions.

Move back to the parent app and now add the child’s system to your interface using the “Add” button. You can use the IP address which should be something like 192.168.1.36, or use the “Find PCs…” button. Fill in the details required, test connection. You should now be connected and can have a look around at the interface.

## Installation Detail

### Graphical Detailed Installation - Windows

#### Parental App

This is easy. Install on your machine, any type of account should work fine. You just install it nothing much to do.

1. Download from [https://software.sumtrol.uk/blighter-restrictor](https://software.sumtrol.uk/blighter-restrictor) or install it directly from [Microsoft Store](https://apps.microsoft.com/detail/9p8w64wnmh63).

2. If you installed from Microsoft Store it should be ready. If you downloaded, either open the file through the browser, this might complain about security but if you downloaded from [https://software.sumtrol.uk/blighter-restrictor/](https://software.sumtrol.uk/blighter-restrictor/) that is the official site, so should be ok. You’re done with this part. You can start it and have a look around but without the child component you can’t do anything.

If you downloaded and the browser didn’t want to run the downloaded file navigate to where it downloaded to, probably “Downloads” and double click the EXE file. It will be called something like “BlighterRestrictor-Setup-1.4.8.exe”, the version may differ.

#### Child App

This is a bit more involved and some steps must be done correctly.

1. You must have your own account on the child’s system with administrator privileges. Create this first if you do not have one. If unsure how, consult your friendly AI or search engine. Do not go further unless you have this as a mistake may lock out the PC without it.

2. If your child's account is an administrator account, I recommend you downgrade it to standard. Consult if you don't know how. The software will still work either way but if the child has administrator privileges they may either subvert or remove the software.

3. Download "BlighterChild-Setup-1.4.8.exe" or later version onto the child system using your administrator account.

4. Double click it to install. Select buttons to start the install. If you get warnings it's ok provided you have downloaded from  [https://software.sumtrol.uk/blighter-restrictor](https://software.sumtrol.uk/blighter-restrictor) or somewhere you confidently trust.

5. There are all sorts of dialogue boxes Windows can throw up with various warnings, below shows some (the exact warnings may differ slightly). If it came from a trusted source, work your way through telling them to run:

<img src="Windows-Child-Install-1.webp" alt="Windows security warning when running the child installer" width="400">

6. You may get a Microsoft SmartScreen warning as below if you run the install straight from the browser instead of clicking on the setup program via the filesystem:

<img src="smartscreen1.webp" alt="SmartScreen Image" width="500">

7. If you receive the above warning click "More info" to be able to progress. The screen below will appear allowing you to select run:

<img src="smartscreen2.webp" alt="SmartScreen Image" width="500">

8. After the above screen you should finally have reached the first actual app install screen, this gives a warning to install the parent app first. It's not essential really just easier:

<img src="warning1.webp" alt="Setup asking whether the parent app is already installed" width="400">

9. The following dialogue box asks you to agree to the licence. It's opensource & free but you must agree to the terms of use. This says some important things for me as the copyright holder. I am providing this version free. You may redistribute it free or even charge for it but there are restrictions you must comply with. But yes you can give it to friends etc:

<img src="licence.webp" alt="Licence agreement screen" width="400">

10. The next screen below requires you to select the child’s logon account name from the drop down box:

<img src="install1.webp" alt="Choosing the child's account" width="400">

11. The next screen, below, sets up a special admin account on the child's system, called "blighter". You need to supply a password. If you have installed this app before, it will offer to re-use the existing password as the example below does. If you untick the box you can change the password:

<img src="install2.webp" alt="Setting the password for the blighter account" width="400">

12. Next the final screen will give you the IP address of the child's system. This should look something like the example below. The address should be something called an RFC1918 non-Internet routed address within your home network. If that makes no sense to you, look it up online or just write the address down. You may need it to link this system to your parent app:

<img src="finish.webp" alt="Final screen showing the child PC's address" width="400">

13. You should now have both apps installed. Time to connect them together so you can control the child's system from yours. The next task is to "add children" or rather make the connection to the systems you installed the child app on.


In the panel on the left, you will see a button labelled "Add" towards the bottom. Click "Add" and follow [Add a child](#add-a-child) below.

### Installation Details - Ubuntu 26.04
This isn't going to be detailed at all. The install on Linux, or Ubuntu 26.04 to be specific, is easier and I will assume the user knows a bit about computers as well

#### Parent App
This is real simple. Download from [Blighter Restrictor Website](https://software.sumtrol.uk/blighter-restrictor). Use apt to install from a terminal using your normal account:

```
  sudo apt install ./blighter-restrictor_<version>_all.deb
```
You should now have the parent app installed and an icon installed in the window manager. You may also launch from a terminal using the command: ```blighter-restrictor```.

#### Child App
This is for the rare cases where your child is using Ubuntu 26.04.
Download the child app from [Blighter Restrictor Website](https://software.sumtrol.uk/blighter-restrictor) again. Using apt from your own account and answering the questions it will ask:

```
sudo apt install ./blighter-child_<version>_all.deb
```
This unlike Windows, should be reasonably quick as some of the components required will already be present on Linux. You can now move back to the parent app and link to the child app. If you look at the lower left hand side on the parent app you should see a button labelled "Add". That adds a link to a child app.

## Using the application
This is nearly all about using the parent app, the child just obeys the parent. Wouldn't that be nice in real life! 

### Managing Connections
#### Add a child
On first use, you need to connect each child to the parent app. This is just authenticating the parent on the child so that you can pass instructions to your child's system and receive data from them. You can add any reasonable number of children and have multiple parents.

You will see on the left side an empty panel and below it some buttons, including an "Add" button. Press the "Add" button and a dialogue box will pop up like the one below:

<img title="Add Child Dialogue" src="AddChild.webp" alt="Add Child Dialogue Box" width="400">

Enter as follows:

+ "Child's name": This can be anything you like, name, nickname, PC name, just an identifier.
+ "PC address": This is the address presented at the end of the child app install. If you didn't record it, don't worry, try pressing "Find PCs..." button. With luck it will find it anyway. It only finds PCs with the child app correctly installed.
+ "Child username": This has to be exactly the name used for the child's account on their system
+ "Admin login": is prefilled with the default used during child install; "blighter". Accept this unless you changed it.
+ "Admin password": This was the one set during child app install for use only by this application.
+ "SSH port": This will default to 22, unless you really know what you are doing leave default.

You should "Test connection" before you save to be sure it can connect & finally save it.

#### Edit a child
Not much to say here, it pops up the same dialogue box so you can change or correct settings. It is possible you will lose connection due to the child's address changing, this happens infrequently. Many home routers, especially when a system has not connected to WiFi for a while (days or weeks), will give them a different address when they return. You can use "Find PCs..." to locate it again. There are other ways and ways to stop routers re-assigning addresses but that's not for this document. You can look them up online.

#### Remove, Test, Reconnect, Log out.
They do what they say on the tin. Not sure why you would ever use "Log out" but you can. It logs out the connection between child & parent apps. It does not log you, personally, out of anything.

Reconnect dialogue:

<img title="Reconnect Dialogue" src="reconnect.webp" alt="Reconnect To Child Dialogue Box" width="400">

#### Child connected and tested!
You are now ready to use the app.

# Using Blighter Restrictor
Blighter Restrictor's GUI works using tabs or pages for different functions; Filters, Controls, Activity & PC.
When you switch child or page on the parent app, sometimes it needs to go and fetch data from the child. This can take a few seconds, please allow up to approximately 10 secs. Similarly setting data back on the child may require a few seconds.

## Filters

<img title="Web Filters Page" src="Filters_V1.4.7.webp" alt="Web filters page" width="">

Here you can decide what web sites your child can access.

Across the top of the page are 3 check boxes that provide or not, special access. 

1. **Allow Discord** A lot of children use this to communicate with friends by text, voice and video. Discord uses a lot of different ways to do this hence it is easier to use a single check box than trying to change all the channels individually.
2. **Block Opera** Opera browser provides a free VPN which can bypass Blighter so this blocks the download and use of Opera. Most VPNs require payment so we have assumed that if you have paid you know VPN capability and don't want to control your child's Internet access.
3. **Home network access** You almost certainly want this checked to allow your child to access other equipment on your home network such as printers or storage devices. However, you may want to stop a young child using whole reams of paper.
The use current network button just refills the current network address if it has been changed or lost.

### Web Filtering
Here you control access to web sites. Blighter tries to force all web site access through a digital filter that you control. You can only block on whole web sites according to their domain name. The domain name is the www.website.com piece of the url. This version of Blighter cannot see which actual pages are being accessed from the site. The Pro version will.

#### Block all or Allow all
The next row contains 2 radio buttons to either block all or allow all. The web filter can work in 2 modes. In block all mode you add a small number of web sites that you allow access to. In allow all, the reverse, you allow all websites except for a few that are blocked.

#### How the lists of web sites or domains works
To add a domain or website you enter the name such as .example.com The leading dot "." is important. That tells the filter to not only block (or allow subject to mode) https://example.com but also https://www.example.com and https://www.subsite.example.com etc.

Using www.example.com would block (or allow) only https://www.example.com It would not affect https://www.subsite.example.com

When ready you press the "Apply to PC" button at the bottom right and the restrictions are sent to the child's system. The other buttons are self-explanatory.

## Controls
This is quite a big & busy screen. It provides some quick blunt controls, a means of scheduling access and the ability to log the child's system out or shut it down and what sort of warnings you may want sent to them.

<img title="Controls Page" src="Controls_V1.4.7.webp" alt="Controls Page" width="">

The button at the top "Read from PC" should be clicked to ensure you have the latest data. As this app may be used by multiple parents and guardians the state may have been altered from another system.

The top panel, "Internet access" provides a choice of filtered, block all & open all. These are different from the effect on the prior Filters page. On this page they are fast blunt switches. 

+ **Filtered:** This really just means the access control is based on that prior "Filters" page. 
+ **Block all:** Blocks every website and Discord. The home network (printers, storage etc.) follows the "Home network access" tick box on the Filters page: ticked, it stays available; unticked, it is blocked too. Either way the parent app can always reach the child's PC, so you don't lose control.
+ **Open all:** This literally opens everything, no filtering or restrictions

Next panel down is, **"Login times"**. This allows you to set times when the child can use the computer. Outside the times set they are immediately either logged out or the PC shutdown. If they are using the PC as they approach the end of scheduled time you can choose to set warnings prior to them being logged out. You can also override the current day's schedule as a one-off.

The green lines are just a visualisation showing when logon will succeed.

Down to the next panel, **"PC clock"**, this allows you to force the child's PC clock to roughly align with yours, give or take 2 mins. This is to ensure the child cannot avoid lock out to schedule by changing the clock. Also, if their clock has just accidentally gone wrong it prevents them being locked out when they shouldn't be.

The final panel, **"This PC"**, allows you to force an ad-hoc logout, restart or shutdown. Maybe you agreed they should finish early that day and didn't change the scheduled time.


## Activity
The activity page shows you which Internet sites your child is visiting. 

<img title="Activity Page" src="Blocked_V1.4.7.webp" alt="Activity page showing sites the child has visited" width="">

You can select how much of the access log from the child PC is loaded to your PC. The text lines highlighted in red are where the child tried to access sites you blocked using the Filters page. The normal black font shows sites that the child can reach. If you decide one needs to be added to the Filters, simply right click on it and a context menu will appear.

## PC

This page simply provides some status information on the child's PC, it also shows the raw content of the config files on the child's PC. This is what is actually used by the services on the child PC. It is of little use unless you are in touch with your geek side:

<img title="PC status page" src="PC_V1.4.7.webp" alt="Image showing PC status page" width="">

If you're wondering what "Squid" is, it's the web proxy service that sits between the child user and the Internet and allows monitor & control of access.

# Upgrades
You should, mistakes and omissions excepted, be able to upgrade simply by running the later setup and install packages. The upgrades will use existing configurations so you won't need to set everything up again. 

# Geeky stuff
If you have a bit of knowledge of operating systems it is possible to install upgrades on the child systems remotely. It is likely possible on Linux to perform the first install too. Windows not so often as a functioning SSH setup is required. If it is not installed it will be after the first attended install. 

Once you have SSH you can install using SCP & SSH terminal.

## Windows CLI commands:

---
It's possible to perform a remote upgrade of the child app onto Windows. You could do the first install remotely if you already have the means to run commands on the child's system. However, to perform remote first install, you must provide all the information it requires.

First move the new setup executable onto the Windows machine, use scp or whatever works for you. Then use this command:

### `BlighterChild-Setup-1.4.8.exe`

Without options it asks its questions on screen. For a silent install:

```
BlighterChild-Setup-1.4.8.exe /VERYSILENT /SUPPRESSMSGBOXES /CHILD=<username>
                              [/KEEPPASSWORD] [/NOPRIVATE] [/REPLACESQUID]
```

| Option | Purpose |
|---|---|
| /CHILD=\<username\> | The child's account. Required for a silent install |
| /KEEPPASSWORD | Keeps the existing `blighter` password. This is what happens anyway on an upgrade, unless BLIGHTER_ADMIN_PASSWORD is set. Not for a first install, as there is no password to keep |
| /NOPRIVATE | Does not mark the home network as Private. By default a Public network is changed to Private, which the parent app needs to connect |
| /REPLACESQUID | Replaces a Squid proxy that another program installed, after saving its settings. Without this switch, a silent install will stop and change nothing if it finds one. Not needed to upgrade Blighter's own Squid |

These four are Blighter's own and only work with a silent install. A new `blighter` account takes its password from BLIGHTER_ADMIN_PASSWORD.

### Standard installer options

Both are Inno Setup installers, so they also accept its standard options. The useful ones are /SILENT, /VERYSILENT, /SUPPRESSMSGBOXES, /NORESTART and /LOG="\<file\>". These belong to Inno Setup, not Blighter.

### Blighter child options

| Switch        | If you leave it out                                                                                                                                                                  | If you add it                                        |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------- |
| /KEEPPASSWORD | The blighter password is set from the BLIGHTER_ADMIN_PASSWORD environment variable. If that isn't set, an existing account keeps its password, but a new install stops with an error | An existing blighter account keeps its password      |
| /NOPRIVATE    | A network Windows calls Public is changed to Private, which the parent app needs to connect                                                                                          | The network is left as it is                         |
| /REPLACESQUID | If another program installed Squid, a silent install stops and changes nothing                                                                                                                  | That Squid is replaced, after its settings are saved |

#### A typical silent upgrade would use:
**NOTE:- The install can take quite a while and no progress is shown, up to 15 mins is possible:**

In PowerShell, from the folder holding the setup file. Keep the connection open until it finishes; `0` means success.

```
(Start-Process .\BlighterChild-Setup-1.4.8.exe -ArgumentList '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /CHILD=<username> /KEEPPASSWORD' -Wait -PassThru).ExitCode
```
#### A typical remote first install:
You will need existing terminal access (or of course it could be done over VNC or RDP) to access the child machine. The following is a potential example, using powershell, note the password for the blighter account is passed as an environment variable. **NOTE:- The install can take quite a while and no progress is shown, up to 30 mins is possible:**
```
$env:BLIGHTER_ADMIN_PASSWORD = Read-Host "Password for blighter"
(Start-Process .\BlighterChild-Setup-1.4.8.exe -ArgumentList '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /CHILD=<username>' -Wait -PassThru).ExitCode
Remove-Item Env:BLIGHTER_ADMIN_PASSWORD
```

---
#### Double-click tools - "It's all gone horribly wrong on the child!"
If for some reason you can't use the parent app, here are some commands that may be useful to recover the child system.
The commands are located in C:\ProgramData\BlighterChild folder. There are other commands in there that are used in operation but not described here.

These ask for administrator rights themselves and take no options.

| File | Purpose |
|---|---|
| `Blighter-Details.cmd` | Menu: shows the address, repairs the connection, changes the password |
| `Blighter Open All.cmd` | Opens all access, like open all on the controls tab of the parent app |
| `Blighter Filtered.cmd` | Sets child state as "filtered" on the controls tab of the parent app |
| `Remove Blighter Child.cmd` | Removes the Blighter Child app |

---

## Linux CLI commands
Generally the Linux processes are more reliable but there are similar commands

### `blighter-setup`

```
sudo blighter-setup <child-username> [--no-discord] [--replace-squid]
sudo blighter-setup --details
sudo blighter-setup --password
sudo blighter-setup --remove [--yes]
sudo blighter-setup --banner
```

| Option | Purpose |
|---|---|
| `<child-username>` | Sets up this PC for that account. Safe to run again |
| `--no-discord` | Blocks Discord. Without it, a new setup allows Discord and a repeat run keeps the earlier choice |
| `--no-voice` | Older name for `--no-discord` |
| `--replace-squid` | Replaces a Squid configuration made by something else without asking |
| `--details` | Shows the address for the parent app, then checks and repairs the connection |
| `--password` | Changes the `blighter` account's password |
| `--remove` | Removes Blighter, asking questions as it goes |
| `--remove --yes` | Removes Blighter without asking. `--yes` must come second |
| `--banner` | Rewrites the SSH banner and SSH settings. Used by package upgrades |

### `blighter-firewall`

```
sudo blighter-firewall start|restart|stop|status
```

| Command | Purpose |
|---|---|
| `start` | Applies the child's firewall rules |
| `restart` | Same as `start` |
| `stop` | Removes the rules. The child can then bypass Squid until it is started again |
| `status` | Lists the rules in force |

### Services

These are standard `systemctl` names, useful for checking:

| Service | Purpose |
|---|---|
| `blighter-firewall.service` | Runs `blighter-firewall start` at boot |
| `blighter-login.timer` | Runs `blighter-apply tick` every minute |

---
