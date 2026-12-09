---
title: 润乾报表平台 dataSphereServlet存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: 润乾报表平台
published: '2025-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ciwhZ_ZcQHS6dEUQtJCj4jT-jG_VMb7j2YnMhC4TBV6vLfFjigbmb4Ox5MJYzD4BBNXOJA9ZxC5vveKUoDR0dmbWtj9CRc88CcO4TIqB1_lCfAa4ZNZmrFdzd_en
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8dataSphereServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3034803.html
- https://www.secevery.com/toBugInfo?id=1815637432650080258
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8dataSphereServlet%E6%8E%A5%E5%8F%A3%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6850.html
- https://c.raqsoft.com.cn/article/1719456776914?p=1&m=0
- https://cn-sec.com/archives/2662430.html
- https://github.com/adminlove520/pocWiki/blob/main/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8dataSphereServlet%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
---

# 润乾报表平台 dataSphereServlet存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ciwhZ_ZcQHS6dEUQtJCj4jT-jG_VMb7j2YnMhC4TBV6vLfFjigbmb4Ox5MJYzD4BBNXOJA9ZxC5vveKUoDR0dmbWtj9CRc88CcO4TIqB1_lCfAa4ZNZmrFdzd_en) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：润乾报表平台
- **收录日期**：2025-09-01
- **PoC 状态**：Not yet public

## 描述

润乾报表平台dataSphereServlet存在任意文件读取漏洞，攻击者在未授权的情况下可以读取服务器上的敏感文件，从而获取配置、凭据或用户数据，导致信息泄露甚至进一步入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8dataSphereServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3034803.html
- https://www.secevery.com/toBugInfo?id=1815637432650080258
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8dataSphereServlet%E6%8E%A5%E5%8F%A3%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6850.html
- https://c.raqsoft.com.cn/article/1719456776914?p=1&m=0
- https://cn-sec.com/archives/2662430.html
- https://github.com/adminlove520/pocWiki/blob/main/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8dataSphereServlet%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
