---
title: 湖南建研工程质量检测系统 /Applications/Bid/Download.cshtml 文件读取漏洞
cve: ''
severity: 严重
type: 文件读取
vendor: ''
product: 湖南建研工程质量检测系统
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1lznLkp_4tM2uWiLL_XXW4KCfcIJuQL0TJag37ILzas6fyUyR3gplE19NHbD44QVxgeAPz_kYB561tRbdZXK3kK7gSomNnucWt1yJhyf8W0R4mEdgAqRAAysnfix3Zw8gVkqoFRRl_AylyQ89YF9_7DjS6g
references:
- https://blog.csdn.net/qq_44905116/article/details/142092483
- https://cn-sec.com/archives/2737801.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8DownLoad2.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2734136.html
- https://www.ddpoc.com/DVB-2023-5549.html
---

# 湖南建研工程质量检测系统 /Applications/Bid/Download.cshtml 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1lznLkp_4tM2uWiLL_XXW4KCfcIJuQL0TJag37ILzas6fyUyR3gplE19NHbD44QVxgeAPz_kYB561tRbdZXK3kK7gSomNnucWt1yJhyf8W0R4mEdgAqRAAysnfix3Zw8gVkqoFRRl_AylyQ89YF9_7DjS6g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取
- **影响产品**：湖南建研工程质量检测系统
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

湖南建研检测系统是一种用于监控和管理产品质量的系统,它通过对产品进行检测和分析,帮助企业提高产品质量,减少质量问题和风险,并提供数据支持用于决策和改进湖南建研检测系统的Download接口存在任意文件读取漏洞。攻击者可以通过构造特定的请求读取系统中的敏感文件，可能导致敏感信息泄露，对系统安全造成威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_44905116/article/details/142092483
- https://cn-sec.com/archives/2737801.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8DownLoad2.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2734136.html
- https://www.ddpoc.com/DVB-2023-5549.html
