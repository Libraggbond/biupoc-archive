---
title: Smartbi FileResource SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: smartbi
product: Smartbi
published: '2024-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/npCgOYJ7L3qTh9uiR_VcQ9o_MNWpdwbTmFpQbY5uoAIlSKSEzikeRINAVzGcTjr_Hb74-zfKjQSsXs9TRkA
references:
- https://github.com/emadshanab/goby-poc/blob/main/Smartbi%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.json
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/SmartBi/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://www.ddpoc.com/DVB-2024-8004.html
- https://www.venustech.com.cn/new_type/aqtg/20191212/18245.html
- https://avd.aliyun.com/high-risk/list?page=27
- https://x.threatbook.com/v5/article?threatInfoID=54597
- https://le1a.github.io/
- https://www.ch35tnut.com/zh-cn/vulnerability/smartbi-rce/
- https://zhi.oscs1024.com/4485.html
- http://www.ol4three.com/2021/01/18/WEB/Exploit/Smartbi-%E6%BC%8F%E6%B4%9E%E6%80%BB%E7%BB%93/
- https://www.greynoise.io/resources/noiseletter-february-2026
- https://avd.aliyun.com/detail?id=AVD-2023-1678174
- https://idocdown.com/app/articles/blogs/detail/17330
- https://security.zone.ci/e/tags/?tagname=smartbi
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://ddpoc.com/DVB-2023-4671.html
- https://security.zone.ci/vulns/index_5295.html
---

# Smartbi FileResource SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/npCgOYJ7L3qTh9uiR_VcQ9o_MNWpdwbTmFpQbY5uoAIlSKSEzikeRINAVzGcTjr_Hb74-zfKjQSsXs9TRkA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Smartbi
- **收录日期**：2024-08-19
- **PoC 状态**：Not yet public

## 描述

Smarbi是由思迈特软件开发的一款企业级商业智能和大数据分析平台，满足用户在企业级报表、数据可视化分析、自助分析平台、数据挖掘建模、AI智能分析等大数据分析需求。攻击者除了可以利用SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/emadshanab/goby-poc/blob/main/Smartbi%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.json
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/SmartBi/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://www.ddpoc.com/DVB-2024-8004.html
- https://www.venustech.com.cn/new_type/aqtg/20191212/18245.html
- https://avd.aliyun.com/high-risk/list?page=27
- https://x.threatbook.com/v5/article?threatInfoID=54597
- https://le1a.github.io/
- https://www.ch35tnut.com/zh-cn/vulnerability/smartbi-rce/
- https://zhi.oscs1024.com/4485.html
- http://www.ol4three.com/2021/01/18/WEB/Exploit/Smartbi-%E6%BC%8F%E6%B4%9E%E6%80%BB%E7%BB%93/
- https://www.greynoise.io/resources/noiseletter-february-2026
- https://avd.aliyun.com/detail?id=AVD-2023-1678174
- https://idocdown.com/app/articles/blogs/detail/17330
- https://security.zone.ci/e/tags/?tagname=smartbi
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://ddpoc.com/DVB-2023-4671.html
- https://security.zone.ci/vulns/index_5295.html
