---
title: Wireless HART Fieldgate SWG70 wgestcgi filename参数-目录遍历
cve: ''
severity: 中危
type: 目录遍历
vendor: ''
product: Wireless HART Fieldgate SWG70
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Sv9fXw4N9Ydt9SJXdOF44Ki42l9DTcA3i4ZJGvXFgr7FqTyGCDT-6PdqnjLJEeif7lr_uWcMtpZIEXck5XrdLEIitIG1Z2PE4v14a8XosEW8Ndz2JtmiufQYkQ
references:
- https://www.ddpoc.com/DVB-2021-725.html
---

# Wireless HART Fieldgate SWG70 wgestcgi filename参数-目录遍历

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Sv9fXw4N9Ydt9SJXdOF44Ki42l9DTcA3i4ZJGvXFgr7FqTyGCDT-6PdqnjLJEeif7lr_uWcMtpZIEXck5XrdLEIitIG1Z2PE4v14a8XosEW8Ndz2JtmiufQYkQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：目录遍历
- **影响产品**：Wireless HART Fieldgate SWG70
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】WirelessHART Fieldgate SWG70 【涉及版本】WirelessHART Fieldgate SWG70 3.0 【漏洞描述】WirelessHART FieldgateSWG70无线网关的/fcgi-bin/wgsetcgi文件由于没有对用户的输入引入安全措施，使得攻击者可以往参数filename输入多个../,实现目录跳转，读取系统中的任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-725.html
