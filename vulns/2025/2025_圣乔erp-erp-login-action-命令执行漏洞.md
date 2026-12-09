---
title: 圣乔ERP /erp/login.action 命令执行漏洞
cve: ''
severity: 高危
type: AI,命令执行
vendor: ''
product: 圣乔ERP
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HeNyHZUu_TINBw-Uqqbms5XIlTggSMqUw1AHkLU-6kf3-3p1P_DmL6d8npzlpwKzJtA2i7wDf4c01OPBbx4vMj59D4K6HYg1LA
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9Flogin.action%E5%AD%98%E5%9C%A8Struts2%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3500436.html
- https://github.com/Nriver/wy876-POC
- https://blog.csdn.net/idhalashao/article/details/144458588
- https://download.csdn.net/blog/column/10118303/144054473
- https://github.com/Sec-Fork/POC-20250106
- https://wiki.shikangsi.com/post/5391/
- https://cn-sec.com/archives/tag/zh
---

# 圣乔ERP /erp/login.action 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HeNyHZUu_TINBw-Uqqbms5XIlTggSMqUw1AHkLU-6kf3-3p1P_DmL6d8npzlpwKzJtA2i7wDf4c01OPBbx4vMj59D4K6HYg1LA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：AI,命令执行
- **影响产品**：圣乔ERP
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

圣乔ERP系统是杭州圣乔科技有限公司开发的一款企业级管理软件，旨在为企业提供一套全面、集成化的管理解决方案，帮助企业实现资源的优化配置和高效利用。该系统集成了财务、人力资源、生产、销售、供应链等多个业务模块，实现了企业内外部信息的无缝连接和实时共享。适用于各种规模的企业，特别是需要实现资源优化配置、提高运营效率和管理水平的企业。它可以帮助企业解决传统管理方式中存在的信息孤岛、数据重复输入、信息传递滞后等问题，提高企业的整体竞争力。由于圣乔ERP系统使用Struts2开发框架组件，存在历史Struts2远程代码执行漏洞，未经身份验证的远程攻击者可利用此漏洞执行任意系统命令

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9Flogin.action%E5%AD%98%E5%9C%A8Struts2%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3500436.html
- https://github.com/Nriver/wy876-POC
- https://blog.csdn.net/idhalashao/article/details/144458588
- https://download.csdn.net/blog/column/10118303/144054473
- https://github.com/Sec-Fork/POC-20250106
- https://wiki.shikangsi.com/post/5391/
- https://cn-sec.com/archives/tag/zh
