---
title: edusoho 教培系统 classroom-course-statistics 任意文件读取漏洞（CNVD-2023-03903）
cve: ''
severity: 严重
type: 命令执行,目录遍历,文件读取
vendor: ''
product: edusoho教培系统
published: '2023-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JDVPZ2ixzcXIyeHC9UcQsDhWPVIHqUvbIdc3Qtg5m2JMiQpHvr7ZFw9ykPy26KkRSl5PvI9MCH1Xu2PZIqsVv11DbesiRew1l45LEAn3w7LGcndP2lTWfTt7V-sQC7-R6DCYGaV0DoJzHos37c2NIF6BKpBq5YWUxg
references:
- https://gobysec.net/updates#Arbitrary
---

# edusoho 教培系统 classroom-course-statistics 任意文件读取漏洞（CNVD-2023-03903）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JDVPZ2ixzcXIyeHC9UcQsDhWPVIHqUvbIdc3Qtg5m2JMiQpHvr7ZFw9ykPy26KkRSl5PvI9MCH1Xu2PZIqsVv11DbesiRew1l45LEAn3w7LGcndP2lTWfTt7V-sQC7-R6DCYGaV0DoJzHos37c2NIF6BKpBq5YWUxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,目录遍历,文件读取
- **影响产品**：edusoho教培系统
- **收录日期**：2023-06-28
- **PoC 状态**：Not yet public

## 描述

EduSoho教培系统是由杭州阔知网络科技有限公司研发的开源网校系统,该教培系统&lt;v22.4.7&nbsp;存在未授权任意文件读取漏洞，通过该漏洞攻击者可以读取到config/parameters.yml文件的内容，拿到该文件中保存的secret值以及数据库账号密码等敏感信息。拿到secret值后，攻击者可以结合symfony框架_fragment路由实现RCE

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Arbitrary
