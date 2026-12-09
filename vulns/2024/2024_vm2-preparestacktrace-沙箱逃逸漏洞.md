---
title: vm2 prepareStackTrace 沙箱逃逸漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: vm2 prepareStackTrace
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JNXszlp7WQmgZbpPDXYf9Z3HQDNFC_iNcvy5pUFo-ZgHMFkNZiSsVqchvdwuBI3ieTJO-T52SBIgtd2Cf7-zoV4
references: []
---

# vm2 prepareStackTrace 沙箱逃逸漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JNXszlp7WQmgZbpPDXYf9Z3HQDNFC_iNcvy5pUFo-ZgHMFkNZiSsVqchvdwuBI3ieTJO-T52SBIgtd2Cf7-zoV4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：vm2 prepareStackTrace
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

vm2是nodejs实现的一个沙箱环境。vm2存在沙箱逃逸漏洞，此漏洞是在处理异步错误时操作不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
