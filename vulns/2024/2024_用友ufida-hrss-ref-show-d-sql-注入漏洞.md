---
title: 用友Ufida /hrss/ref.show.d SQL 注入漏洞
cve: ''
severity: 严重
type: 两高一弱,SQL注入
vendor: 用友
product: 用友Ufida
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f-JSam1ZfMDIlZ3Z_TylHwu9_XGwYhde5wwxLQcXQz3PqsmV9MiLDVUVPiYq8HNV3rfO3uKCSdbTR0j3KlPQ0royMoXPYQ
references:
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://download.xray.cool/vul/453vul.pdf
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://paper.vulsee.com/Dictionary-Of-Pentesting/Files/web_dirs_CN_all.txt
---

# 用友Ufida /hrss/ref.show.d SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f-JSam1ZfMDIlZ3Z_TylHwu9_XGwYhde5wwxLQcXQz3PqsmV9MiLDVUVPiYq8HNV3rfO3uKCSdbTR0j3KlPQ0royMoXPYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：两高一弱,SQL注入
- **影响产品**：用友Ufida
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

用友NC系统是一种企业资源规划（ERP）解决方案，广泛应用于企业管理流程中。该漏洞存在于用友NC系统的 /hrss/ref.show.d 接口中，攻击者可以通过特制的SQL注入语句获取数据库中的敏感信息（如管理员密码、用户个人信息），甚至在高权限情况下向服务器写入恶意代码，进一步获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://download.xray.cool/vul/453vul.pdf
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://paper.vulsee.com/Dictionary-Of-Pentesting/Files/web_dirs_CN_all.txt
