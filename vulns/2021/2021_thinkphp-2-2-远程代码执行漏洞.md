---
title: ThinkPHP <=2.2 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: php
product: PHP
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nJe-OnQ1thGuM1IVaelvdfa4LlYYTe5tVTGpRCSbTc-_n0BuIVFlaHR9CyBtlWlB3u0xrlzLMH9HbkV8fWKQnj6P
references:
- https://blog.csdn.net/hovcfuti/article/details/133816751
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/ThinkPHP-2.x-%E4%BB%BB%E6%84%8F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://developer.aliyun.com/article/1099615
- https://blog.csdn.net/qq_45925514/article/details/125126772
- https://cloud.tencent.com/developer/article/1961073
- https://zone.huoxian.cn/d/1213-thinkphp-2x
- https://github.com/Threekiii/Vulnerability-Wiki
---

# ThinkPHP <=2.2 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nJe-OnQ1thGuM1IVaelvdfa4LlYYTe5tVTGpRCSbTc-_n0BuIVFlaHR9CyBtlWlB3u0xrlzLMH9HbkV8fWKQnj6P) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

ThinkPHP <=2.2 代码注入漏洞指的是由于 ThinkPHP 2.2 或更早版本框架中对传入的参数过滤不严格，可以传入代码片段作为参数值，从而导致远程代码执行漏洞。该漏洞会导致攻击者可以在服务器上执行任意的攻击代码，窃取服务器上的敏感信息甚至通过系统提权方式控制服务器，危害十分严重。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/hovcfuti/article/details/133816751
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/ThinkPHP-2.x-%E4%BB%BB%E6%84%8F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://developer.aliyun.com/article/1099615
- https://blog.csdn.net/qq_45925514/article/details/125126772
- https://cloud.tencent.com/developer/article/1961073
- https://zone.huoxian.cn/d/1213-thinkphp-2x
- https://github.com/Threekiii/Vulnerability-Wiki
