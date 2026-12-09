---
title: 联软IT安全运维管理系统Log4j远程命令执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: apache
product: 联软IT安全运维管理系统
published: '2021-12-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xXasXqsfpY7G3lIXtwye3Vp2fE_tWB-V2b3dHjQwR-hCDGqBS7NroM0g6Fg-piPKbuHGyVdqZswmplEDcsF-KxEKIRswu3j6yU057NPiPO-Bhg
references:
- https://www.ddpoc.com/DVB-2021-3154.html
---

# 联软IT安全运维管理系统Log4j远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xXasXqsfpY7G3lIXtwye3Vp2fE_tWB-V2b3dHjQwR-hCDGqBS7NroM0g6Fg-piPKbuHGyVdqZswmplEDcsF-KxEKIRswu3j6yU057NPiPO-Bhg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：联软IT安全运维管理系统
- **收录日期**：2021-12-21
- **PoC 状态**：Not yet public

## 描述

联软IT安全运维管理系统使用了Log4j，Log4j是Apache的一个开源项目，该漏洞产生的原因在于Log4j在记录日志的过程中会对日志内容进行判断，如果内容中包含了${，则Log4j会认为此字符属于JNDI远程加载类的地址。使用了log4j来记录404报错页面或者header报错页面的应用会遭受该漏洞影响，攻击者可以构造恶意的参数值进行远程命令执行，控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3154.html
