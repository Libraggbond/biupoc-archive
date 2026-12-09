---
title: Metinfo系统message.class.php文件id参数-SQL注入
cve: ''
severity: 中危
type: SQL注入
vendor: metinfo
product: MetInfo
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8IQ6xHSQypQQZu6Wa_1UFs5AivfuzgfjCihKj6y6wSxPQmpLpDWP-Z1UB6fx_P_HJHNrJKNtk2HJqArYB4qHFn7dxdSGO-O00WFaF24vTtTV
references:
- https://www.ddpoc.com/DVB-2021-407.html
---

# Metinfo系统message.class.php文件id参数-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8IQ6xHSQypQQZu6Wa_1UFs5AivfuzgfjCihKj6y6wSxPQmpLpDWP-Z1UB6fx_P_HJHNrJKNtk2HJqArYB4qHFn7dxdSGO-O00WFaF24vTtTV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：MetInfo
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Metinfo系统 【涉及版本】Metinfo 6.1.2 【漏洞描述】MetInfo企业建站系统采用PHP+Mysql架构，于2009年发布，又称米拓企业建站系统。MetInfo通过简单的安装和可视化编辑设置就能够在互联网搭建独立的企业网站，能够极大的降低企业建站成本。其Common类的初始化函数的过滤有缺陷，导致用户可以输入恶意代码，引发基于布尔的sql注入

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-407.html
