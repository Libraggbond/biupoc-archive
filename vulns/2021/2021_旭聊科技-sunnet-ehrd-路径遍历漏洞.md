---
title: 旭聊科技 Sunnet eHRD 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: ''
product: Sunnet eHRD
published: '2021-12-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jbu-GYtODr5F52CHflejSQ3Y66j0CmH2c39YguMfLngoFKrfjpLthxswYjMJoofh2HxH-6f0vHaEkwkqGHRQTvgpWPMo5Q
references: []
---

# 旭聊科技 Sunnet eHRD 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jbu-GYtODr5F52CHflejSQ3Y66j0CmH2c39YguMfLngoFKrfjpLthxswYjMJoofh2HxH-6f0vHaEkwkqGHRQTvgpWPMo5Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Sunnet eHRD
- **收录日期**：2021-12-01
- **PoC 状态**：Not yet public

## 描述

旭聊科技 Sunnet eHRD是中国台湾旭聊科技公司的一套人才管理系统。该系统支持人才管理和绩效管理等。 Sunnet eHRD 存在路径遍历漏洞，该漏洞源于Sunnet eHRD对url中的特殊字符过滤不足。攻击者可利用该漏洞在没有身份验证的情况下进行路径遍历攻击，访问受限路径并下载系统文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
