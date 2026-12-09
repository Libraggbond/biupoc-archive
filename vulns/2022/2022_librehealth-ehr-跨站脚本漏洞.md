---
title: LibreHealth EHR 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: LibreHealth EHR
published: '2022-06-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2_A7XSixphDTq8rw7RH6jOh0c3PSEHAfRnopMnwLQjNTrmPfXLEHVPRR1D-Kofm_GAWuxw2MD4-7XLQbzw
references: []
---

# LibreHealth EHR 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2_A7XSixphDTq8rw7RH6jOh0c3PSEHAfRnopMnwLQjNTrmPfXLEHVPRR1D-Kofm_GAWuxw2MD4-7XLQbzw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：LibreHealth EHR
- **收录日期**：2022-06-15
- **PoC 状态**：Not yet public

## 描述

LibreHealth EHR是一个以临床为中心的电子健康记录 (EHR) 系统，其设计既易于开箱即用使用，也可定制用于各种医疗保健环境。 LibreHealth EHR 2.0.0版本存在跨站脚本漏洞，该漏洞源于interface/main/finder/finder_navigation.php页面对于参数缺少过滤和转义。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
