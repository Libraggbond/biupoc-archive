---
title: Western Digital MyCloud /php/remoteBackups.php 路径存在远程命令执行
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Western Digital MyCloud
published: '2023-03-27 17:40:30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zv02ne3xYv-EqzmqJIzAz1ISNeYMu-nOUC1_lVLFKyoaNGYn994iMZEbg1SLRMG5XnYyyySC5UowErPSC4IygCktHlW8_LT6r09Wa5nlYnsnd9C5c6Vm0l9Gsscgl6TIsvDi8owTfFs
references:
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://www.cnblogs.com/studyskill/p/6546813.html
- https://mrxn.net/jswz/west-nas-remoteBackups-rce.html
- https://www.securify.nl/advisory/western-digital-my-cloud-vulnerable-to-multiple-command-injection-vulnerabilities/
- https://nosec.org/m/share/2664.html
- https://www.h3c.com/cn/d_201701/968939_30003_0.htm
---

# Western Digital MyCloud /php/remoteBackups.php 路径存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zv02ne3xYv-EqzmqJIzAz1ISNeYMu-nOUC1_lVLFKyoaNGYn994iMZEbg1SLRMG5XnYyyySC5UowErPSC4IygCktHlW8_LT6r09Wa5nlYnsnd9C5c6Vm0l9Gsscgl6TIsvDi8owTfFs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Western Digital MyCloud
- **收录日期**：2023-03-27 17:40:30
- **PoC 状态**：Not yet public

## 描述

Western Digital MyCloud是个人云存储设备，将存储设备连接到现有的网络上来提供数据和文件服务。 Western Digital My Cloud的/web/php/remoteBackups.php文件jobName参数存在命令注入漏洞，可使攻击者获取设备的管理员权限，攻陷设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://www.cnblogs.com/studyskill/p/6546813.html
- https://mrxn.net/jswz/west-nas-remoteBackups-rce.html
- https://www.securify.nl/advisory/western-digital-my-cloud-vulnerable-to-multiple-command-injection-vulnerabilities/
- https://nosec.org/m/share/2664.html
- https://www.h3c.com/cn/d_201701/968939_30003_0.htm
