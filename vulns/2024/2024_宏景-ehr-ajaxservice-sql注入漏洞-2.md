---
title: 宏景 eHR ajaxService SQL注入漏洞 2
cve: ''
severity: 中危
type: Injection
vendor: 宏景
product: 宏景eHRajaxService
published: '2024-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BqTxEsIK4fSBI42zJyBgdGQsFY3Eif6-Fw_AagTrBdnpWU9EjwoFHlmKlcB_W8uZ8cnsjvkQy_nnqNMW4YKPFnZGiA
references:
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E7%B3%BB%E7%BB%9FajaxService%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitea.com/Run0nceEx/POC/src/branch/main/%E5%AE%8F%E6%99%AFOA
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getSdutyTree%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-7812.html
- http://152.67.113.27/articles/%E5%AE%8F%E6%99%AFeHR+ajaxajaxService+SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0_10874271_csdn.html
- https://cn-sec.com/archives/2758384.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%BA%932024.html
- https://www.secrss.com/articles/54590
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://blog.csdn.net/qq_36618918/article/details/135557652
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdo60
- https://wwlib.cn/index.php/artread/artid/10940.html
- https://github.com/eeeeeeeeee-code/POC
---

# 宏景 eHR ajaxService SQL注入漏洞 2

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BqTxEsIK4fSBI42zJyBgdGQsFY3Eif6-Fw_AagTrBdnpWU9EjwoFHlmKlcB_W8uZ8cnsjvkQy_nnqNMW4YKPFnZGiA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：宏景eHRajaxService
- **收录日期**：2024-08-09
- **PoC 状态**：Not yet public

## 描述

宏景存在SQL注入漏洞，此漏洞是由于 ajaxService 对请求中的参数数据验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20240918/blob/main/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E7%B3%BB%E7%BB%9FajaxService%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitea.com/Run0nceEx/POC/src/branch/main/%E5%AE%8F%E6%99%AFOA
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getSdutyTree%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-7812.html
- http://152.67.113.27/articles/%E5%AE%8F%E6%99%AFeHR+ajaxajaxService+SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0_10874271_csdn.html
- https://cn-sec.com/archives/2758384.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%BA%932024.html
- https://www.secrss.com/articles/54590
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://blog.csdn.net/qq_36618918/article/details/135557652
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdo60
- https://wwlib.cn/index.php/artread/artid/10940.html
- https://github.com/eeeeeeeeee-code/POC
