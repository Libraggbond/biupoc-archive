---
title: RubedoCMS的img页面-任意文件读取
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: RubedoCMS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DaxFAfiYHZo-bztl2XXshxATa6_p4W6_7Z45DiA-CsH_Mw2zUCtEVAtS2gcxfkMYMr-PYkVlAt7u67S-jpwPEdD72A
references:
- https://www.ddpoc.com/DVB-2021-525.html
---

# RubedoCMS的img页面-任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DaxFAfiYHZo-bztl2XXshxATa6_p4W6_7Z45DiA-CsH_Mw2zUCtEVAtS2gcxfkMYMr-PYkVlAt7u67S-jpwPEdD72A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：RubedoCMS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】RubedoCMS 【涉及版本】Rubedo 3.4.0 【漏洞描述】Rubedo是一个开源数字化平台，具有用户行为定制，预测分析和营销自动化等功能。Rubedo的版本3.4.0在主题组件中包含目录泄露漏洞，允许未经身份验证的攻击者读取服务目录根路径之外的任意文件，如/theme/default/img/%2e%2e/../可以读取/etc/passwd文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-525.html
