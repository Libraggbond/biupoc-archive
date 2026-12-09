---
title: 东胜物流软件 /MvcShipping/MsBaseInfo/GetProParentModuTreeList SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZYAKv33QKB5n8qFEQCQVtWWBJmWFSubp9GTAZsJfLfyD2DUYF83rufUfFqFNwkf_OGGBgQuqPydqezNENW6ifuBkfmr-nM7su5VqGsLOFSXXQ2QqOW9aDBDOrwn8ntuRMT-KLkxCLioNNyaVfLXV
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetProParentModuTreeList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/dongsheng-MsBaseInfo-GetProParentModuTreeList-sqli.html
- https://www.gm7.org/archives/37536
- https://mrxn.net/record/202601
- https://deded.de/archives/c998b748-a3cb-4294-a899-7d02d4c3047c
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.ddpoc.com/poc/DVB-2023-5087.html
---

# 东胜物流软件 /MvcShipping/MsBaseInfo/GetProParentModuTreeList SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZYAKv33QKB5n8qFEQCQVtWWBJmWFSubp9GTAZsJfLfyD2DUYF83rufUfFqFNwkf_OGGBgQuqPydqezNENW6ifuBkfmr-nM7su5VqGsLOFSXXQ2QqOW9aDBDOrwn8ntuRMT-KLkxCLioNNyaVfLXV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是青岛东胜伟业软件有限公司一款集订单管理、仓库管理、运输管理等多种功能于一体的物流管理软件。该公司初创于2004年11月（前身为青岛景宏物流信息技术有限公司），专注于航运物流相关环节的产品和服务。东胜物流信息管理系统货代版采用MS-SQLserver大型数据库，结合B/S+C/S的程序架构，流程简捷、严密、灵活，功能强大。具有良好的口碑和广泛的覆盖率。东胜物流软件 GetProParentModuTreeList&nbsp; 接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用&nbsp;SQL&nbsp;注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetProParentModuTreeList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/dongsheng-MsBaseInfo-GetProParentModuTreeList-sqli.html
- https://www.gm7.org/archives/37536
- https://mrxn.net/record/202601
- https://deded.de/archives/c998b748-a3cb-4294-a899-7d02d4c3047c
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.ddpoc.com/poc/DVB-2023-5087.html
