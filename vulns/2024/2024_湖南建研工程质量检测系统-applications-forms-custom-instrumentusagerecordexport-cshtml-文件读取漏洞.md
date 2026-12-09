---
title: 湖南建研工程质量检测系统 /Applications/Forms/Custom/InstrumentUsageRecordExport.cshtml 文件读取漏洞
cve: ''
severity: 严重
type: 文件读取
vendor: ''
product: 湖南建研工程质量检测系统
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4cGqfhY8FSMdaF6T_7wkdN2ntOaA3JaO5r3d9eVej-HJLL9H8FDtYi0i5RMmmdpYqCM8sDfRDjpFA5nxQhwaKY9ieCNYE2C9b31od5rn3NCUX9-6FIFFi8oujyDYwIV_YS2IbVqeJtSuNyP8fFL8KUOycScsZDNPpR2J9LXPxFmzjQH2XxWZUj9R7fG2rXjg
references:
- https://blog.csdn.net/qq_44905116/article/details/142092483
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/4249525215
- https://cn-sec.com/archives/2737801.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8DownLoad2.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2782989.html
---

# 湖南建研工程质量检测系统 /Applications/Forms/Custom/InstrumentUsageRecordExport.cshtml 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4cGqfhY8FSMdaF6T_7wkdN2ntOaA3JaO5r3d9eVej-HJLL9H8FDtYi0i5RMmmdpYqCM8sDfRDjpFA5nxQhwaKY9ieCNYE2C9b31od5rn3NCUX9-6FIFFi8oujyDYwIV_YS2IbVqeJtSuNyP8fFL8KUOycScsZDNPpR2J9LXPxFmzjQH2XxWZUj9R7fG2rXjg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取
- **影响产品**：湖南建研工程质量检测系统
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

湖南建研检测系统是一种用于监控和管理产品质量的系统,它通过对产品进行检测和分析,帮助企业提高产品质量,减少质量问题和风险,并提供数据支持用于决策和改进湖南建研工程质量检测系统的InstrumentUsageRecordExport接口存在任意文件读取漏洞。攻击者可以通过构造特定的请求读取系统中的敏感文件，可能导致敏感信息泄露，对系统安全造成严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_44905116/article/details/142092483
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/4249525215
- https://cn-sec.com/archives/2737801.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8DownLoad2.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2782989.html
