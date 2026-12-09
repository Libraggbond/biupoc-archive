---
title: 泛微ecology 9.0 LoginSSO.%2520jsp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微ecology 9.0
published: '2023-09-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DjBIdaMJ8SXnPzn-HG-IruQCGsp51Au2KwQ6onVL9HzpN-FbJEjtRah_5bAmzjWYMUdkoJXQjySofqmvHoOyJqNZ_J0TOdcLdiATU16q
references:
- https://www.cnblogs.com/pursue-security/p/17677275.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-LoginSSO.jsp-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E-CNVD-2021-33202.md
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B3%9B%E5%BE%AEE-cology-LoginSSO.jsp%E5%AD%98%E5%9C%A8QL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CNVD-2021-33202).md
- https://www.ctfiot.com/83778.html
- https://www.hackjie.com/docs/3336.html
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Cology%20LoginSSO.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%20CNVD-2021-33202.html
- https://cn-sec.com/archives/2308218.html
---

# 泛微ecology 9.0 LoginSSO.%2520jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DjBIdaMJ8SXnPzn-HG-IruQCGsp51Au2KwQ6onVL9HzpN-FbJEjtRah_5bAmzjWYMUdkoJXQjySofqmvHoOyJqNZ_J0TOdcLdiATU16q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微ecology 9.0
- **收录日期**：2023-09-19
- **PoC 状态**：Not yet public

## 描述

泛微ecology9.0 存在SQL注入漏洞，可通过SQL注入可获取敏感信息甚至获取到服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17677275.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-LoginSSO.jsp-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E-CNVD-2021-33202.md
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B3%9B%E5%BE%AEE-cology-LoginSSO.jsp%E5%AD%98%E5%9C%A8QL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CNVD-2021-33202).md
- https://www.ctfiot.com/83778.html
- https://www.hackjie.com/docs/3336.html
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Cology%20LoginSSO.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%20CNVD-2021-33202.html
- https://cn-sec.com/archives/2308218.html
