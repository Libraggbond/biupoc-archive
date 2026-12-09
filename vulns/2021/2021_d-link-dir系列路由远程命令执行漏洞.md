---
title: D-Link-DIR系列路由远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: d-link
product: D-Link
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i0ghbxXv-4JjG6PzxILMPIwgu3-msJDu7y1muahnO82oiWDFNky8txc00plcyz7_3SEwoNcJNO7DI2RY6KX6yf4rXRko-AeD-w
references:
- https://www.ddpoc.com/DVB-2021-2230.html
---

# D-Link-DIR系列路由远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i0ghbxXv-4JjG6PzxILMPIwgu3-msJDu7y1muahnO82oiWDFNky8txc00plcyz7_3SEwoNcJNO7DI2RY6KX6yf4rXRko-AeD-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：D-Link
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

友讯集团（D-Link）成立于1986年，1994年10月于台湾证券交易所挂牌上市，为台湾第一家上市的网络公司，以自创D-Link品牌行销全球，产品遍及100多个国家。该漏洞的前提是有未授权任意文件上传漏洞利用hedwig.cgi上传xml文件，获取管理员用户名和密码,利用已获取的密码通过authentication.cgi模块成功登陆后利用NTP服务器的命令注入漏洞实现命令执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2230.html
