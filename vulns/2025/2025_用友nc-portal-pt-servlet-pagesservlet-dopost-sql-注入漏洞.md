---
title: 用友NC /portal/pt/servlet/pagesServlet/doPost SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱2025,盲注
vendor: 用友
product: 用友NC
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VkxJT6mhXI4A9mGS9bGYNfS_nRSdb9q63QSrSL5QxUrfAZn2EcYb7qo9SM87if0aBj81UQ7wYWKFsyFb3GtUrLIqzkR6Ad8KhGnW8UEiun-yZSPz
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-pagesServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/2820878.html
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-ufida-nc-pagesservlet-sqli.yaml
- https://cn-sec.com/archives/2817523.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49425
- https://cn-sec.com/archives/2820815.html
- https://m.10100.com/article/36994790
- https://cn-sec.com/archives/2812421.html
---

# 用友NC /portal/pt/servlet/pagesServlet/doPost SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VkxJT6mhXI4A9mGS9bGYNfS_nRSdb9q63QSrSL5QxUrfAZn2EcYb7qo9SM87if0aBj81UQ7wYWKFsyFb3GtUrLIqzkR6Ad8KhGnW8UEiun-yZSPz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：用友NC
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

用友NC是一款企业管理软件，提供全面的企业资源计划（ERP）解决方案。用友NC的 /portal/pt/servlet/pagesServlet/doPost 接口存在SQL注入漏洞，攻击者可以通过该漏洞向数据库发送恶意SQL语句，从而获取敏感数据或对数据库进行未授权操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-pagesServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/2820878.html
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-ufida-nc-pagesservlet-sqli.yaml
- https://cn-sec.com/archives/2817523.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49425
- https://cn-sec.com/archives/2820815.html
- https://m.10100.com/article/36994790
- https://cn-sec.com/archives/2812421.html
