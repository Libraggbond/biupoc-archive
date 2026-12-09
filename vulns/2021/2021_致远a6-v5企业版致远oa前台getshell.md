---
title: 致远A6-V5企业版致远OA前台getshell
cve: ''
severity: 严重
type: 任意文件上传
vendor: 致远
product: 致远OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i_laecjLU-4PSvKLEguFPi7n29qQzIHG2n0ClrxWv8VTbNytinOV1GVbWR6TdjAGOnodKaJCezZCf-4stBeVhA
references:
- https://www.ddpoc.com/DVB-2021-2174.html
---

# 致远A6-V5企业版致远OA前台getshell

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i_laecjLU-4PSvKLEguFPi7n29qQzIHG2n0ClrxWv8VTbNytinOV1GVbWR6TdjAGOnodKaJCezZCf-4stBeVhA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：致远OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

A6协同管理软件是新一代面向中小型企业基于互联网的高效协同工作平台。融入先进的管理理念，以提升企业内部行为管理为主导，实现流程快速审批、传播组织文化建设、全程共享的沟通和处理。一套在业内性价比比较高的管理与协同工具。致远OAA6-V5企业版存在一个目录穿越的漏洞，攻击者通过构造带有%2e%2e/的特殊请求方法，绕过系统对权限的校验，访问后台文件上传的方法，达到任意文件上传的效果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2174.html
