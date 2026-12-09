---
title: 宏景 eHR ajaxService SQL注入漏洞 1
cve: ''
severity: 中危
type: Injection
vendor: 宏景
product: 宏景eHR
published: '2024-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xDK_neAu2J3pGd5JIKM4ijL-YuUsLnFg36OGqKIYOUoBa9I3OXtH8ezf5GdYJZjyRrNd6zOavQtFmgCFsqupKmO2xA
references:
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E7%B3%BB%E7%BB%9FajaxService%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E7%B3%BB%E7%BB%9FajaxService%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitea.com/Run0nceEx/POC/src/branch/main/%E5%AE%8F%E6%99%AFOA
- https://www.secrss.com/articles/54590
- https://blog.csdn.net/qq_36618918/article/details/135557652
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://ddpoc.com/DVB-2024-7812.html
- http://152.67.113.27/articles/%E5%AE%8F%E6%99%AFeHR+ajaxajaxService+SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0_10874271_csdn.html
- https://stack.chaitin.com/vuldb/detail?id=d9dbe920-46b9-47eb-91b2-a10892a250ea
- https://cn-sec.com/archives/2758384.html
---

# 宏景 eHR ajaxService SQL注入漏洞 1

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xDK_neAu2J3pGd5JIKM4ijL-YuUsLnFg36OGqKIYOUoBa9I3OXtH8ezf5GdYJZjyRrNd6zOavQtFmgCFsqupKmO2xA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：宏景eHR
- **收录日期**：2024-08-14
- **PoC 状态**：Not yet public

## 描述

宏景存在SQL注入漏洞，此漏洞是由于 ajaxService 对请求中的参数数据验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20240918/blob/main/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E7%B3%BB%E7%BB%9FajaxService%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E7%B3%BB%E7%BB%9FajaxService%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitea.com/Run0nceEx/POC/src/branch/main/%E5%AE%8F%E6%99%AFOA
- https://www.secrss.com/articles/54590
- https://blog.csdn.net/qq_36618918/article/details/135557652
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://ddpoc.com/DVB-2024-7812.html
- http://152.67.113.27/articles/%E5%AE%8F%E6%99%AFeHR+ajaxajaxService+SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0_10874271_csdn.html
- https://stack.chaitin.com/vuldb/detail?id=d9dbe920-46b9-47eb-91b2-a10892a250ea
- https://cn-sec.com/archives/2758384.html
