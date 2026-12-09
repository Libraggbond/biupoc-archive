---
title: 畅捷通T+ /tplus/ajaxpro/Ufida.T.SM.UIP.MultiCompanySettingController.Ufida.T.SM.UIP.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 畅捷通T
published: '2026-02-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eh93Ls197CjcO15i_Sr655hvBCMQEkra9-lX2sSCWDdhDgqANYJNoMJiXDkT-d5f1aRZp2a--XoccehiZbg-UYPyA5KL88RWCdysD6di3UBu9N8jRU1ZNDBF7IexOW-rBUONe8IGTPM26unX7GhI0P3mIAki710gBg
references:
- https://stack.chaitin.com/vuldb/detail/f4ae9a80-58c7-4a5c-a463-ae4e40605880
- https://www.ihonker.com/thread-34095-1-1.html
- https://github.com/Sweelg/QVD-2023-13612_TPlus-SQLvuln
- https://www.cnblogs.com/pursue-security/p/17684691.html
- https://www.secrss.com/articles/55577
- https://cn-sec.com/archives/2578791.html
- https://blog.nsfocus.net/t-sql/
- https://www.cnblogs.com/Domren/articles/19169247
- https://vuldb.com/?id.334610
- https://avd.aliyun.com/detail?id=AVD-2025-14190
- https://www.gm7.org/archives/16508
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%95%85%E6%8D%B7%E9%80%9A-TPlus-CheckMutex%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 畅捷通T+ /tplus/ajaxpro/Ufida.T.SM.UIP.MultiCompanySettingController.Ufida.T.SM.UIP.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eh93Ls197CjcO15i_Sr655hvBCMQEkra9-lX2sSCWDdhDgqANYJNoMJiXDkT-d5f1aRZp2a--XoccehiZbg-UYPyA5KL88RWCdysD6di3UBu9N8jRU1ZNDBF7IexOW-rBUONe8IGTPM26unX7GhI0P3mIAki710gBg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：畅捷通T
- **收录日期**：2026-02-25
- **PoC 状态**：Not yet public

## 描述

“畅捷通T+”是一款基于互联网时代的企业管理软件，主要针对中小型工贸和商贸企业。该漏洞存在于/tplus/ajaxpro/Ufida.T.SM.UIP.MultiCompanySettingController,Ufida.T.SM.UIP.ashx接口中，攻击者可以通过构造恶意的SQL语句，利用该漏洞实现数据库操作，可能导致敏感数据泄露、数据篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/f4ae9a80-58c7-4a5c-a463-ae4e40605880
- https://www.ihonker.com/thread-34095-1-1.html
- https://github.com/Sweelg/QVD-2023-13612_TPlus-SQLvuln
- https://www.cnblogs.com/pursue-security/p/17684691.html
- https://www.secrss.com/articles/55577
- https://cn-sec.com/archives/2578791.html
- https://blog.nsfocus.net/t-sql/
- https://www.cnblogs.com/Domren/articles/19169247
- https://vuldb.com/?id.334610
- https://avd.aliyun.com/detail?id=AVD-2025-14190
- https://www.gm7.org/archives/16508
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%95%85%E6%8D%B7%E9%80%9A-TPlus-CheckMutex%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
