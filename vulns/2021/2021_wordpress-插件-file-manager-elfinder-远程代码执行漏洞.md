---
title: WordPress 插件 'File Manager' elFinder 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: wordpress
product: File Manager
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TY2UPENpT2j-1OopGUS-AK724dRt8IaPwwoRG1PNKvBAb4i_Xflia38NjSd5yEP5j1E5kHQY3DUMSHwz4JDf9nTfEPVDpbarIzL39MlQkFiiU0RwCQMHdAyeDWA
references:
- https://www.ddpoc.com/DVB-2021-2109.html
---

# WordPress 插件 'File Manager' elFinder 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TY2UPENpT2j-1OopGUS-AK724dRt8IaPwwoRG1PNKvBAb4i_Xflia38NjSd5yEP5j1E5kHQY3DUMSHwz4JDf9nTfEPVDpbarIzL39MlQkFiiU0RwCQMHdAyeDWA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：File Manager
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

在远程主机上运行的WordPress应用程序具有“文件管理器”插件的版本，由于elFinder的包含不当，该版本受远程代码执行漏洞的影响。未经身份验证的远程攻击者可以通过将特制请求发送到connector.minimal.php文件来利用此漏洞，以在易受攻击的WordPress站点上执行远程代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2109.html
