---
title: 通天星 CMSV6 /808gps/StandardReportMediaAction_getImage.action 文件 filePath 参数 文件读取漏洞
cve: ''
severity: 严重
type: 文件读取
vendor: ''
product: 通天星CMSV6
published: '2024-05-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zuMS9CDrYPlL1a1wauQXrY0_NQdtY2nwvC7yciiVYkKCMWpjyzhVyHKQY2G8sODE_1z92C7v2u0T7F0wcge3UnTz46SdE4z9cHIGKMvdWlZMsxHT-3SMf5dlIUhN1QUVmOjuEE76_QDy1rmqcSa2MFSY_qshKGyQ8y9bXehP
references:
- https://gobysec.net/updates#g-sky
---

# 通天星 CMSV6 /808gps/StandardReportMediaAction_getImage.action 文件 filePath 参数 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zuMS9CDrYPlL1a1wauQXrY0_NQdtY2nwvC7yciiVYkKCMWpjyzhVyHKQY2G8sODE_1z92C7v2u0T7F0wcge3UnTz46SdE4z9cHIGKMvdWlZMsxHT-3SMf5dlIUhN1QUVmOjuEE76_QDy1rmqcSa2MFSY_qshKGyQ8y9bXehP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取
- **影响产品**：通天星CMSV6
- **收录日期**：2024-05-24
- **PoC 状态**：Not yet public

## 描述

通天星CMSV6广泛应用于公交车、出租车、物流车等商用车辆，以及警车、消防车等特种车辆，提高车辆安全性和管理效率，帮助用户了解车辆运行情况，提供有效证据支持事故调查和纠纷解决。由于通天星CMSV6的StandardReportMediaAction_getImage.action文件的filePath参数存在任意文件读取漏洞,攻击者利用此漏洞可以读取服务器内配置文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#g-sky
