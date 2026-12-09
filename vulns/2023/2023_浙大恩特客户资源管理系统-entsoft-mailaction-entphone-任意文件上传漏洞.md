---
title: 浙大恩特客户资源管理系统 /entsoft/MailAction.entphone 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 浙大恩特
product: 浙大恩特客户资源管理系统
published: '2023-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kqwEsIYP2t1FmnAHii50h2DSXU1iED-QlTn6fefCWvZSEPoCSUGfaikNO7RQXwmfi86g3GTvMEWNrCVGJc9ng0ZJ0rgeyUcSxi44URTPU35XfS-ursX4fFZUzT6lykXlU9OyXUhlm7qgmX4LdnXzi8RPsvf5
references:
- https://cn-sec.com/archives/2221249.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E5%92%8Csql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/techblog/detail/178
- https://blog.csdn.net/qq_44905116/article/details/137118512
- https://cn-sec.com/archives/3767453.html
- https://developer.aliyun.com/article/1376004
- https://www.ddpoc.com/poc/DVB-2023-5393.html
- https://blog.csdn.net/zkaqlaoniao/article/details/134831017
- https://www.ctfiot.com/144862.html
- https://github.com/ZXX-9527/enter_poc
- https://cn-sec.com/archives/2196260.html
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/entCRM.md
---

# 浙大恩特客户资源管理系统 /entsoft/MailAction.entphone 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kqwEsIYP2t1FmnAHii50h2DSXU1iED-QlTn6fefCWvZSEPoCSUGfaikNO7RQXwmfi86g3GTvMEWNrCVGJc9ng0ZJ0rgeyUcSxi44URTPU35XfS-ursX4fFZUzT6lykXlU9OyXUhlm7qgmX4LdnXzi8RPsvf5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：浙大恩特客户资源管理系统
- **收录日期**：2023-11-21
- **PoC 状态**：Not yet public

## 描述

MailAction 接口存在任意文件上传，允许攻击者向系统上传任意恶意JSP文件，从而可能导致潜在的远程执行代码攻击。该漏洞可能会对系统的完整性和安全性产生严重影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2221249.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E5%92%8Csql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/techblog/detail/178
- https://blog.csdn.net/qq_44905116/article/details/137118512
- https://cn-sec.com/archives/3767453.html
- https://developer.aliyun.com/article/1376004
- https://www.ddpoc.com/poc/DVB-2023-5393.html
- https://blog.csdn.net/zkaqlaoniao/article/details/134831017
- https://www.ctfiot.com/144862.html
- https://github.com/ZXX-9527/enter_poc
- https://cn-sec.com/archives/2196260.html
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/entCRM.md
