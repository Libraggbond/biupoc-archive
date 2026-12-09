---
title: Western Digital MyCloud /web/backups/usb_backup.php 路径存在远程命令执行
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Western Digital MyCloud
published: '2023-03-27 17:41:00'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UOhisof2If49FK1G4KweuLw3gQPLlrGNtVpqR6SUBb1rBF9WY7jekRgYkRSyNR8szp7p0QX9LKQcf9cJKboj4-UST1TK-0ZR2tmjjrFpxYtaaEhupFyF7kfIbG01-_xHMD2UbwoCsYAQ
references:
- https://mrxn.net/jswz/west-nas-usb_backup-rce.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://mrxn.net/jswz/west-nas-remoteBackups-rce.html
- https://cn-sec.com/archives/4464904.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-00116
- https://www.h3c.com/cn/d_201701/968939_30003_0.htm
- https://ddpoc.com/DVB-2025-9265.html
- https://www.bleepingcomputer.com/news/security/critical-wd-my-cloud-bug-allows-remote-command-injection/
- https://bnbdr.github.io/posts/wd/
- https://github.com/bnbdr/wd-rce
---

# Western Digital MyCloud /web/backups/usb_backup.php 路径存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UOhisof2If49FK1G4KweuLw3gQPLlrGNtVpqR6SUBb1rBF9WY7jekRgYkRSyNR8szp7p0QX9LKQcf9cJKboj4-UST1TK-0ZR2tmjjrFpxYtaaEhupFyF7kfIbG01-_xHMD2UbwoCsYAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Western Digital MyCloud
- **收录日期**：2023-03-27 17:41:00
- **PoC 状态**：Not yet public

## 描述

Western Digital MyCloud是个人云存储设备，将存储设备连接到现有的网络上来提供数据和文件服务。Western Digital My Cloud的/web/backups/usb_backup.php文件taskname参数存在命令注入漏洞，可使攻击者获取设备的管理员权限，攻陷设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/west-nas-usb_backup-rce.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://mrxn.net/jswz/west-nas-remoteBackups-rce.html
- https://cn-sec.com/archives/4464904.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-00116
- https://www.h3c.com/cn/d_201701/968939_30003_0.htm
- https://ddpoc.com/DVB-2025-9265.html
- https://www.bleepingcomputer.com/news/security/critical-wd-my-cloud-bug-allows-remote-command-injection/
- https://bnbdr.github.io/posts/wd/
- https://github.com/bnbdr/wd-rce
