---
title: 迅饶科技X2Modbus网关多个接口信息泄露漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: ''
product: 迅饶科技X2 Modbus网关
published: '2024-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uaTdxDnY8odJDeeahznk512cSbu_jYx8nNK108e5UVFWmNf8w9Ixfn0wOCkA4iLDk62r6v13YjmEf61iEVwSigOya8PFllE0zlJJKYfccHakncs
references:
- https://blog.csdn.net/m0_66808441/article/details/146780488
- https://github.com/zan8in/wy876-POC/blob/main/X2Modbus/X2Modbus%E7%BD%91%E5%85%B3GetUser%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214031
- https://cn-sec.com/archives/2607485.html
- https://cn-sec.com/archives/3002559.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.ddpoc.com/DVB-2024-6350.html
- https://github.com/eeeeeeeeee-code/POC
- https://www.ddpoc.com/DVB-2025-10120.html
---

# 迅饶科技X2Modbus网关多个接口信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uaTdxDnY8odJDeeahznk512cSbu_jYx8nNK108e5UVFWmNf8w9Ixfn0wOCkA4iLDk62r6v13YjmEf61iEVwSigOya8PFllE0zlJJKYfccHakncs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：迅饶科技X2 Modbus网关
- **收录日期**：2024-04-26
- **PoC 状态**：Not yet public

## 描述

迅饶科技X2Modbus网关存在信息泄露漏洞，此漏洞是由于未充分验证用户输入GetUser等接口的数据导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/m0_66808441/article/details/146780488
- https://github.com/zan8in/wy876-POC/blob/main/X2Modbus/X2Modbus%E7%BD%91%E5%85%B3GetUser%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214031
- https://cn-sec.com/archives/2607485.html
- https://cn-sec.com/archives/3002559.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.ddpoc.com/DVB-2024-6350.html
- https://github.com/eeeeeeeeee-code/POC
- https://www.ddpoc.com/DVB-2025-10120.html
