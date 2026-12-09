---
title: 泛微OA E-Cology ReceiveTodoRequestByJson SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微OA
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oo0j8KUZw0ug7Ngj6LYqpEKaETtv5wYTyuHG4SOmE_AK1wSM6v1jSSpGu9Dt3aPcLYv5fLuZwqDzZCO3tkXk1UYgK0eToif4Ab_eyIrVd4GEbhu_5A
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-getSqlData-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://nosec.org/m/share/3030.html
- https://blog.csdn.net/weixin_43981050/article/details/131679936
- https://nec.hbue.edu.cn/59/d4/c7778a219604/page.htm
- http://www.mianhuage.com/1687.html
- https://www.anquanke.com/post/id/188224
- https://www.cnblogs.com/ffx1/p/12653555.html
- https://bbs.chaitin.cn/topic/629
- https://www.secrss.com/articles/54070
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Cology%20WorkflowCenterTreeData%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://mrxn.net/jswz/fanwei-ecology-getdata-sqli.html
---

# 泛微OA E-Cology ReceiveTodoRequestByJson SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oo0j8KUZw0ug7Ngj6LYqpEKaETtv5wYTyuHG4SOmE_AK1wSM6v1jSSpGu9Dt3aPcLYv5fLuZwqDzZCO3tkXk1UYgK0eToif4Ab_eyIrVd4GEbhu_5A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微OA
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-getSqlData-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://nosec.org/m/share/3030.html
- https://blog.csdn.net/weixin_43981050/article/details/131679936
- https://nec.hbue.edu.cn/59/d4/c7778a219604/page.htm
- http://www.mianhuage.com/1687.html
- https://www.anquanke.com/post/id/188224
- https://www.cnblogs.com/ffx1/p/12653555.html
- https://bbs.chaitin.cn/topic/629
- https://www.secrss.com/articles/54070
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Cology%20WorkflowCenterTreeData%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://mrxn.net/jswz/fanwei-ecology-getdata-sqli.html
