---
title: 方德桌面操作系统org.cdos.update接口import_offilne_patch函数本地提权漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: 方德桌面操作系统
published: '2024-04-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BzxQjAdUop_cnEKeekKLW9Rby-XAS1g_ZhFUey4ObWIHXXlfrVdWJ_a8QRQoCSPcFqxzWdGREV4GDEyGNU-a4g1GQW5_9e86uxqrD9ns6Qu2hOQLHMgWb9CSc7Z3MjxGkRteEUPbdvOhwJNDxEiIynE9tdY
references:
- https://www.ddpoc.com/DVB-2024-6793.html
---

# 方德桌面操作系统org.cdos.update接口import_offilne_patch函数本地提权漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BzxQjAdUop_cnEKeekKLW9Rby-XAS1g_ZhFUey4ObWIHXXlfrVdWJ_a8QRQoCSPcFqxzWdGREV4GDEyGNU-a4g1GQW5_9e86uxqrD9ns6Qu2hOQLHMgWb9CSc7Z3MjxGkRteEUPbdvOhwJNDxEiIynE9tdY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：方德桌面操作系统
- **收录日期**：2024-04-15
- **PoC 状态**：Not yet public

## 描述

方德桌面操作系统org.cdos.update接口所在进程cdosupdate-daemon-launcher进程是root权限，其接口接口import_offilne_patch函数在普通用户权限下可以安装用户指定的deb程序，导致本地提权漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6793.html
