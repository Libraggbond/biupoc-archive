---
title: ddgoo_BB_M2 ftptest.cgi 摄像头-远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: ddgoo
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ay2VtnHfHfkrc_S9oObvnbh83E6oCnuQl-tohQ-1t6hRG8GYfLLxMEevHOI7WlQ8PsE9CEK0pPQ_RuNabcCkg_FNGf1wf6t5iYs8-0s_QA
references:
- https://www.ddpoc.com/DVB-2021-890.html
---

# ddgoo_BB_M2 ftptest.cgi 摄像头-远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ay2VtnHfHfkrc_S9oObvnbh83E6oCnuQl-tohQ-1t6hRG8GYfLLxMEevHOI7WlQ8PsE9CEK0pPQ_RuNabcCkg_FNGf1wf6t5iYs8-0s_QA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：ddgoo
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ddgoo_BB_M2摄像头 【漏洞描述】该系统的set_ftp.cgi参数设置页面，是用于设置FTP服务的相关参数，如绑定IP、FTP用户名密码等。它会把相关的参数写入到内部的变量中，然后通过访问ftptest.cgi 会读取内部变量写入到/tmp/ftpupload.sh并执行。由于没有对关键字符做过滤，导致可以将shell命令注入到脚本文件中。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-890.html
