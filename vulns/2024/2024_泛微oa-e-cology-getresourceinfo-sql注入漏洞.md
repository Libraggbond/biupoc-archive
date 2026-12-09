---
title: 泛微OA E-cology getResourceInfo SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微OA
published: '2024-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EK-S_fyr1AEll3s_JWezMrIzXOUaoJSX2CVBFBEx_omiFEARLnouxDNy6rEeUhH0tk1O1SdIAy57E-0XW2xwJwfo0e7di8wAeMTZwA
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-getSqlData-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/14158
- https://bbs.chaitin.cn/topic/629
- https://zhuanlan.zhihu.com/p/625931869
- https://www.huaweicloud.com/notice/2018/20191011162229000.html
- https://download.sangfor.com.cn/d2da6043e3ae4a1bb69f0f5d8d2e73b0.pdf
- https://www.cnblogs.com/pursue-security/p/17677247.html
- https://www.aliyun.com/product/news/15034
- https://itc.zju.edu.cn/_upload/article/files/a2/0b/43e70d424108a8219364221a66ec/cfeb6342-a948-4bee-9a2e-393bedaec011.docx
- https://blog.csdn.net/qq_50854662/article/details/129661544
- https://www.ctfiot.com/83778.html
- https://itc.suibe.edu.cn/2023/0224/c16927a156400/page.htm
- https://mp.weixin.qq.com/s?__biz=MzIwMDk1MjMyMg==&...
- https://cloud.tencent.com/developer/article/1521478
- https://avd.aliyun.com/detail?id=AVD-2023-1658086
- https://www.weaver.com.cn/cs/security/edm20230821_kdielfrovkewpiiuyrtewtw.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-09903
- https://dev.rivers.ctopt.cn/blog/cq70jnqp1rhtmlvvdqa0
---

# 泛微OA E-cology getResourceInfo SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EK-S_fyr1AEll3s_JWezMrIzXOUaoJSX2CVBFBEx_omiFEARLnouxDNy6rEeUhH0tk1O1SdIAy57E-0XW2xwJwfo0e7di8wAeMTZwA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微OA
- **收录日期**：2024-11-14
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-getSqlData-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/14158
- https://bbs.chaitin.cn/topic/629
- https://zhuanlan.zhihu.com/p/625931869
- https://www.huaweicloud.com/notice/2018/20191011162229000.html
- https://download.sangfor.com.cn/d2da6043e3ae4a1bb69f0f5d8d2e73b0.pdf
- https://www.cnblogs.com/pursue-security/p/17677247.html
- https://www.aliyun.com/product/news/15034
- https://itc.zju.edu.cn/_upload/article/files/a2/0b/43e70d424108a8219364221a66ec/cfeb6342-a948-4bee-9a2e-393bedaec011.docx
- https://blog.csdn.net/qq_50854662/article/details/129661544
- https://www.ctfiot.com/83778.html
- https://itc.suibe.edu.cn/2023/0224/c16927a156400/page.htm
- https://mp.weixin.qq.com/s?__biz=MzIwMDk1MjMyMg==&...
- https://cloud.tencent.com/developer/article/1521478
- https://avd.aliyun.com/detail?id=AVD-2023-1658086
- https://www.weaver.com.cn/cs/security/edm20230821_kdielfrovkewpiiuyrtewtw.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-09903
- https://dev.rivers.ctopt.cn/blog/cq70jnqp1rhtmlvvdqa0
