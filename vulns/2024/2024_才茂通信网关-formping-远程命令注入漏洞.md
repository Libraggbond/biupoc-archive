---
title: 才茂通信网关 formping 远程命令注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: 才茂通信网关
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hEegivzk7A813ESNg85cteb8mT8gGwjR5-RqJeny66zjHkXHIKSVOrjM_BP84lmgq-k5CHLeAPfuBAwk7FBaBmNDuF_vzuOz4S5ZOLoTmQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E6%89%8D%E8%8C%82%E9%80%9A%E4%BF%A1-%E7%BD%91%E5%85%B3-formping-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ctfiot.com/126482.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-21966
- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E6%89%8D%E8%8C%82%E9%80%9A%E4%BF%A1%20%E7%BD%91%E5%85%B3%20formping%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/18541
- https://peiqi.wgpsec.org/dynamic/
---

# 才茂通信网关 formping 远程命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hEegivzk7A813ESNg85cteb8mT8gGwjR5-RqJeny66zjHkXHIKSVOrjM_BP84lmgq-k5CHLeAPfuBAwk7FBaBmNDuF_vzuOz4S5ZOLoTmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：才茂通信网关
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

才茂通信网关存在远程命令注入漏洞。此漏洞是由于formping接口对于接收的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E6%89%8D%E8%8C%82%E9%80%9A%E4%BF%A1-%E7%BD%91%E5%85%B3-formping-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ctfiot.com/126482.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-21966
- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E6%89%8D%E8%8C%82%E9%80%9A%E4%BF%A1%20%E7%BD%91%E5%85%B3%20formping%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/18541
- https://peiqi.wgpsec.org/dynamic/
