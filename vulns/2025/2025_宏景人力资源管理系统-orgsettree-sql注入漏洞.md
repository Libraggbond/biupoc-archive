---
title: 宏景人力资源管理系统 orgsettree SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景人力资源管理系统
published: '2025-07-18 10:20:36'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yvHeUZBSfpLs5sMPY3LOlBp8MgppLKAt2_DciWjNkRbtwGeXMiQWIn3rJ1SXBnvgC3U_8vVhZ1QpJAtK5-uyiSJw-OFles27CeBUSFbyCeot5Gyz
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getSdutyTree%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail?id=d9dbe920-46b9-47eb-91b2-a10892a250ea
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://blog.csdn.net/wan___she__pi/article/details/137012899
- https://gitea.com/Run0nceEx/POC/src/branch/main/%E5%AE%8F%E6%99%AFOA
- https://stack.chaitin.com/techblog/detail/89
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08629
- https://download.sangfor.com.cn/a2b804757c2945f4964704dffd382ef8.pdf
- https://www.secrss.com/articles/54590
- https://blog.csdn.net/qq_33608000/article/details/136733696
- https://github.com/projectdiscovery/nuclei-templates/issues/7985
- https://cn-sec.com/archives/1803744.html
- https://www.secevery.com/toBugInfo?id=1873993719508418562
- https://github.com/Lern0n/Lernon-POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3searchCreatPlanList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.h3c.com/cn/d_202507/2605476_30003_0.htm
- https://github.com/projectdiscovery/nuclei-templates/issues/13351
---

# 宏景人力资源管理系统 orgsettree SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yvHeUZBSfpLs5sMPY3LOlBp8MgppLKAt2_DciWjNkRbtwGeXMiQWIn3rJ1SXBnvgC3U_8vVhZ1QpJAtK5-uyiSJw-OFles27CeBUSFbyCeot5Gyz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景人力资源管理系统
- **收录日期**：2025-07-18 10:20:36
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getSdutyTree%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail?id=d9dbe920-46b9-47eb-91b2-a10892a250ea
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://blog.csdn.net/wan___she__pi/article/details/137012899
- https://gitea.com/Run0nceEx/POC/src/branch/main/%E5%AE%8F%E6%99%AFOA
- https://stack.chaitin.com/techblog/detail/89
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08629
- https://download.sangfor.com.cn/a2b804757c2945f4964704dffd382ef8.pdf
- https://www.secrss.com/articles/54590
- https://blog.csdn.net/qq_33608000/article/details/136733696
- https://github.com/projectdiscovery/nuclei-templates/issues/7985
- https://cn-sec.com/archives/1803744.html
- https://www.secevery.com/toBugInfo?id=1873993719508418562
- https://github.com/Lern0n/Lernon-POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3searchCreatPlanList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.h3c.com/cn/d_202507/2605476_30003_0.htm
- https://github.com/projectdiscovery/nuclei-templates/issues/13351
