---
title: Western Digital MyCloud /users.php 路径存在远程命令执行
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Western Digital MyCloud
published: '2023-03-27 17:40:24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TW7jL4_lbkjxM1hxOvxr7Kahy1-eAXI2jcl8Ywy_LyuJhs6p33-nHP2eQJQYzkbxFSsGnDMFk68sJCS-kIb_G50sox1Rc8Di9VBCFDIUP95T8Uuea7QIW8LUSWg
references:
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://mrxn.net/jswz/west-nas-users-rce.html
- https://cloud.tencent.com/developer/article/2583010
- https://www.anquanke.com/post/id/85673
- https://blog.exploitee.rs/2017/hacking_wd_mycloud/
- https://versprite.com/blog/command-injection-in-the-wd-my-cloud-nas/
- https://www.securify.nl/advisory/western-digital-my-cloud-vulnerable-to-multiple-command-injection-vulnerabilities/
- https://mrxn.net/jswz/west-nas-index-rce.html
---

# Western Digital MyCloud /users.php 路径存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TW7jL4_lbkjxM1hxOvxr7Kahy1-eAXI2jcl8Ywy_LyuJhs6p33-nHP2eQJQYzkbxFSsGnDMFk68sJCS-kIb_G50sox1Rc8Di9VBCFDIUP95T8Uuea7QIW8LUSWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Western Digital MyCloud
- **收录日期**：2023-03-27 17:40:24
- **PoC 状态**：Not yet public

## 描述

Western Digital MyCloud是个人云存储设备，将存储设备连接到现有的网络上来提供数据和文件服务。 Western Digital My Cloud的users.php文件cookie信息存在命令注入漏洞，可使攻击者获取设备的管理员权限，攻陷设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://mrxn.net/jswz/west-nas-users-rce.html
- https://cloud.tencent.com/developer/article/2583010
- https://www.anquanke.com/post/id/85673
- https://blog.exploitee.rs/2017/hacking_wd_mycloud/
- https://versprite.com/blog/command-injection-in-the-wd-my-cloud-nas/
- https://www.securify.nl/advisory/western-digital-my-cloud-vulnerable-to-multiple-command-injection-vulnerabilities/
- https://mrxn.net/jswz/west-nas-index-rce.html
