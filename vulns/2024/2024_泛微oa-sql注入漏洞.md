---
title: 泛微OA SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微OA
published: '2024-12-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CCwYt2ngX54VQVSto-zt6kOjZkZR4kKynaJ5cyFIk2wolJxSSIaLsuvtig9lWSRr-es8
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-WorkflowCenterTreeData-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-getSqlData-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.vackbot.com/archives/mou-oa-xi-tong-wei-shou-quan-sql-zhu-ru-lou-dong-fen-xi
- https://zhuanlan.zhihu.com/p/625931869
- https://www.cnblogs.com/pursue-security/p/17677306.html
- https://www.modb.pro/db/190096
- https://www.aliyun.com/product/news/15034
- https://bbs.chaitin.cn/topic/629
- https://www.ctfiot.com/83778.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology%E6%8E%A5%E5%8F%A3WorkflowServiceXml%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_50854662/article/details/129661544
- https://cloud.tencent.com/developer/article/2443506
- https://download.sangfor.com.cn/d2da6043e3ae4a1bb69f0f5d8d2e73b0.pdf
- https://www.secevery.com/toBugInfo?id=1660854630030176258
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Cology%20browser.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://www.weaver.com.cn/cs/security/edm20230821_kdielfrovkewpiiuyrtewtw.html
- https://zhuanlan.zhihu.com/p/653810927
- https://www.linktrust.net/oday/491.html
- https://mrxn.net/jswz/eoffice-E-mobile-sms_page-detailid-sqli.html
---

# 泛微OA SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CCwYt2ngX54VQVSto-zt6kOjZkZR4kKynaJ5cyFIk2wolJxSSIaLsuvtig9lWSRr-es8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微OA
- **收录日期**：2024-12-17
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-WorkflowCenterTreeData-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-getSqlData-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.vackbot.com/archives/mou-oa-xi-tong-wei-shou-quan-sql-zhu-ru-lou-dong-fen-xi
- https://zhuanlan.zhihu.com/p/625931869
- https://www.cnblogs.com/pursue-security/p/17677306.html
- https://www.modb.pro/db/190096
- https://www.aliyun.com/product/news/15034
- https://bbs.chaitin.cn/topic/629
- https://www.ctfiot.com/83778.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology%E6%8E%A5%E5%8F%A3WorkflowServiceXml%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_50854662/article/details/129661544
- https://cloud.tencent.com/developer/article/2443506
- https://download.sangfor.com.cn/d2da6043e3ae4a1bb69f0f5d8d2e73b0.pdf
- https://www.secevery.com/toBugInfo?id=1660854630030176258
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Cology%20browser.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://www.weaver.com.cn/cs/security/edm20230821_kdielfrovkewpiiuyrtewtw.html
- https://zhuanlan.zhihu.com/p/653810927
- https://www.linktrust.net/oday/491.html
- https://mrxn.net/jswz/eoffice-E-mobile-sms_page-detailid-sqli.html
