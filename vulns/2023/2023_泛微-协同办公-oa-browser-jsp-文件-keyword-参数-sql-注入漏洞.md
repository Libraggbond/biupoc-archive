---
title: 泛微-协同办公 OA browser.jsp 文件 keyword 参数 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微协同办公OA
published: '2023-08-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M8E82aHxNgMK78Ew938uHRdNaa117-Ka-I1JHjtefimZd6_hy2rgPW9eV1TIHRJZYwyA0uzE_0ifaicq2wy28x5peZyVd0s7qtmxAhwdk2n3zWBEswKMM9TGnWcjnu8B5Zm42g
references:
- https://gobysec.net/updates#Weaver
---

# 泛微-协同办公 OA browser.jsp 文件 keyword 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M8E82aHxNgMK78Ew938uHRdNaa117-Ka-I1JHjtefimZd6_hy2rgPW9eV1TIHRJZYwyA0uzE_0ifaicq2wy28x5peZyVd0s7qtmxAhwdk2n3zWBEswKMM9TGnWcjnu8B5Zm42g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微协同办公OA
- **收录日期**：2023-08-04
- **PoC 状态**：Not yet public

## 描述

泛微OA办公系统也称为泛微协同办公系统，是一款以简单、适用、高效为原则打造的优质OA办公系统，该软件内置流程、门户、知识、人事、沟通的20多个功能模块，并采用智能语音交互办公模式，能够完美贴合企业实际需求，为企业打通全程数字化管理。其中 browser.jsp 文件存在SQL注入漏洞，攻击者通过漏洞可以获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Weaver
