---
title: 时空智友企业流程化管控系统 /formservice indexService.notice SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 时空智友
product: 时空智友企业流程化管控系统
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1fcO4iWIYKNcr0kYTfMkJMn4_pQD1LJVnedrcsJWMbkQOL3SLEFcJvI3P5_l0zHso6LHEypsFwBgDgoGj2HxnEix8pwg0j1P36ZnooovA46b-a_lO3LcTtbgpJ-O1aLAejxCdrwY4kM7VohvZnfp6g
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B%E4%BC%81%E4%B8%9A%E6%B5%81%E7%A8%8B%E5%8C%96%E7%AE%A1%E6%8E%A7%E7%B3%BB%E7%BB%9FindexService.notice%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-ksoa-formservice-indexService-notice-id-sqli.html
- https://blog.csdn.net/jd_cx/article/details/148114724
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B%E4%BC%81%E4%B8%9A%E6%B5%81%E7%A8%8B%E5%8C%96%E7%AE%A1%E6%8E%A7%E7%B3%BB%E7%BB%9Fformservice%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-9116.html
- https://cn-sec.com/archives/4000418.html
---

# 时空智友企业流程化管控系统 /formservice indexService.notice SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1fcO4iWIYKNcr0kYTfMkJMn4_pQD1LJVnedrcsJWMbkQOL3SLEFcJvI3P5_l0zHso6LHEypsFwBgDgoGj2HxnEix8pwg0j1P36ZnooovA46b-a_lO3LcTtbgpJ-O1aLAejxCdrwY4kM7VohvZnfp6g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：时空智友企业流程化管控系统
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

时空智友企业流程化管控系统是北京时空智友信息技术有限公司开发的一款企业级流程化管理平台，涵盖流程设计、流程执行、流程监控、流程分析等核心功能模块，帮助企业实现业务流程的自动化和规范化管理。该系统广泛应用于制造、能源、金融、政府等行业，支持复杂业务场景下的流程编排与协同办公。时空智友企业流程化管控系统 /formservice 接口存在SQL注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B%E4%BC%81%E4%B8%9A%E6%B5%81%E7%A8%8B%E5%8C%96%E7%AE%A1%E6%8E%A7%E7%B3%BB%E7%BB%9FindexService.notice%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-ksoa-formservice-indexService-notice-id-sqli.html
- https://blog.csdn.net/jd_cx/article/details/148114724
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B%E4%BC%81%E4%B8%9A%E6%B5%81%E7%A8%8B%E5%8C%96%E7%AE%A1%E6%8E%A7%E7%B3%BB%E7%BB%9Fformservice%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-9116.html
- https://cn-sec.com/archives/4000418.html
