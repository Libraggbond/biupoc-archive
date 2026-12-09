---
title: Apache Skywalking 8.3.0 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: apache
product: Apache SkyWalking
published: '2021-08-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ek2DPlKEL6UUpYWpLLbej15k-vHjRTXEOrMp3TAjmlb1EuLqlZTfVyYz7i5JWkFI0qhm6K_8nBtbzGWtaRpZyQ
references:
- https://www.ddpoc.com/DVB-2021-2709.html
---

# Apache Skywalking 8.3.0 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ek2DPlKEL6UUpYWpLLbej15k-vHjRTXEOrMp3TAjmlb1EuLqlZTfVyYz7i5JWkFI0qhm6K_8nBtbzGWtaRpZyQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Apache SkyWalking
- **收录日期**：2021-08-18
- **PoC 状态**：Not yet public

## 描述

Skywalking历史上存在两次sql注入漏洞，CVE-2020-9483、CVE-2020-13921。经过源码分析，发现两次sql注入漏洞修复并不完善，仍存在一处sql注入漏洞。(该请求无页面入口，需要根据graphql配置文件手动进行请求构造，或许这就是官方遗漏该注入点的原因)Skywalking默认配置下使用的数据库为h2，且使用sa权限启动。于是我们可以先利用任意文件写入函数在classpath中写一个恶意类，然后再使用LINK_SCHEMA函数来加载这个恶意类，实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2709.html
