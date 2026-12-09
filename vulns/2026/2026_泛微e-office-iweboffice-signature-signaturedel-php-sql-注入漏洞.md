---
title: 泛微e-office /iWebOffice/Signature/SignatureDel.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 泛微
product: 泛微e-office
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/y2zhNddOuUmREVO9t5TW32-JUyN_EJfVY4WX7ACUIewVFSZZOzhchBfSQtu1a5CAbwnAWn7d1nI2fuJWS8jfHUaR8z92n_N0k_KvAj-1_L-O6Po
references:
- https://mrxn.net/jswz/eoffice-iWebOffice-Signature-SignatureDel-SignatureID-sqli.html
- https://mrxn.net/tag/sqlmap
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cloud.tencent.com/developer/article/2651910
- https://mrxn.net/tag/%E6%B3%9B%E5%BE%AE
---

# 泛微e-office /iWebOffice/Signature/SignatureDel.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y2zhNddOuUmREVO9t5TW32-JUyN_EJfVY4WX7ACUIewVFSZZOzhchBfSQtu1a5CAbwnAWn7d1nI2fuJWS8jfHUaR8z92n_N0k_KvAj-1_L-O6Po) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：泛微e-office
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

泛微e-office是上海泛微网络科技股份有限公司推出的一款面向中小型企业的标准化协同办公产品，提供文档管理、流程审批、日程管理、会议管理、知识管理、人事管理等功能模块，广泛应用于政府、金融、制造、教育等行业的企事业单位办公自动化建设。泛微e-office的 /iWebOffice/Signature/SignatureDel.php 接口的 SignatureID 参数存在SQL注入漏洞，攻击者可通过构造恶意SQL语句利用RLIKE布尔盲注方式获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/eoffice-iWebOffice-Signature-SignatureDel-SignatureID-sqli.html
- https://mrxn.net/tag/sqlmap
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cloud.tencent.com/developer/article/2651910
- https://mrxn.net/tag/%E6%B3%9B%E5%BE%AE
