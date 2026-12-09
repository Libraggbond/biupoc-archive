---
title: EduSoho 教培系统 open 文件 file 参数文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: EduSoho教培系统
published: '2023-09-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ATs8tD29vaHfadi_CIln1T5ohxlVFDpKkv8jopygWVsSS0JO5zVArnMNPCNxEqsNRUeTUhasJB10hRh4uJNAezSJ7rdiQhYQ9--a-ICP3lXSyJ9RDg
references:
- https://gobysec.net/updates#EduSoho
---

# EduSoho 教培系统 open 文件 file 参数文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ATs8tD29vaHfadi_CIln1T5ohxlVFDpKkv8jopygWVsSS0JO5zVArnMNPCNxEqsNRUeTUhasJB10hRh4uJNAezSJ7rdiQhYQ9--a-ICP3lXSyJ9RDg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：EduSoho教培系统
- **收录日期**：2023-09-28
- **PoC 状态**：Not yet public

## 描述

EduSoho 教培系统是由杭州阔知网络科技研发的开源网校系统。通过向 /app_dev.php/_profiler/open 端点发送 ?file 参数可以读取到 app/config/parameters.yml 文件的内容，拿到该文件中保存的 secret 值以及数据库账号密码等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#EduSoho
