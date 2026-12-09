---
title: 泛微e-office sms_page.php sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微eoffice
published: '2025-02-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EZwv_b1ej6SXo-lvD8erxw6bedrUPkKe9ttR5kbn7UxupNsRDbdNBrwl9XtPsYSyMLpzeNrpbTNcDnD_pSc
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office%E7%B3%BB%E7%BB%9Fsms_page.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/eoffice-E-mobile-sms_page-detailid-sqli.html
- https://blog.csdn.net/jd_cx/article/details/148164746
- https://www.ddpoc.com/DVB-2025-8866.html
- https://cn-sec.com/archives/3888505.html
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0105535
- https://www.cnblogs.com/AtesetEnginner/p/13185614.html
---

# 泛微e-office sms_page.php sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EZwv_b1ej6SXo-lvD8erxw6bedrUPkKe9ttR5kbn7UxupNsRDbdNBrwl9XtPsYSyMLpzeNrpbTNcDnD_pSc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微eoffice
- **收录日期**：2025-02-25
- **PoC 状态**：Not yet public

## 描述

泛微e-office是泛微公司面向中小型组织推出的OA产品,简单易用高效,部署快、投资少。提供免费试用体验。泛微e-office存在sql注入漏洞，攻击者可以构造恶意sql语句获取数据库权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office%E7%B3%BB%E7%BB%9Fsms_page.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/eoffice-E-mobile-sms_page-detailid-sqli.html
- https://blog.csdn.net/jd_cx/article/details/148164746
- https://www.ddpoc.com/DVB-2025-8866.html
- https://cn-sec.com/archives/3888505.html
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0105535
- https://www.cnblogs.com/AtesetEnginner/p/13185614.html
