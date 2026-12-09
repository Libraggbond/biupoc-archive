---
title: U-Mail-代码执行漏洞
cve: ''
severity: 低危
type: 远程命令执行
vendor: ''
product: UMail
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7Kyiow0zIJmwd2ZCOYGS-NZMoDkkBivCUvVcI6_8In2A2LNW98wL-jCPoVXC3KJBwxY
references:
- https://www.ddpoc.com/DVB-2021-1593.html
---

# U-Mail-代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7Kyiow0zIJmwd2ZCOYGS-NZMoDkkBivCUvVcI6_8In2A2LNW98wL-jCPoVXC3KJBwxY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：远程命令执行
- **影响产品**：UMail
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】TVT DVR 【涉及版本】config.dat 【漏洞描述】默认安装的U-Mail使用IIS和PHP中间件，但是以fcgi模式运行的PHP配置中默认cgi.fix_pathinfo=1导致了PHP路径解析漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1593.html
