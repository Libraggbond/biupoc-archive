---
title: Social Groupie 'create_album.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Social Groupie
published: '2009-03-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rrmVbDP4H7-YfYvoAcu6yww-9kSlWvN7Xy52-syOm97NPnQCXDgs7cL2zSd_6QcHtK2Sriyh1asFcTobROjexr7y7EywmWFXLjfR34bL_pk_EmK_ow
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6367
- https://cxsecurity.com/issue/WLB-2009030113
- https://cve.yack.one/vendors/socialgroupie
- https://devhub.checkmarx.com/cve-details/cve-2008-6367/
- https://forums.azcwr.org/post.php?p=FyKIhUusJ9
---

# Social Groupie 'create_album.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rrmVbDP4H7-YfYvoAcu6yww-9kSlWvN7Xy52-syOm97NPnQCXDgs7cL2zSd_6QcHtK2Sriyh1asFcTobROjexr7y7EywmWFXLjfR34bL_pk_EmK_ow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Social Groupie
- **收录日期**：2009-03-03
- **PoC 状态**：Not yet public

## 描述

Social Groupie是一个社交网络脚本，如同Facebook。 Ajax的脚本及应用。 Social Groupie的Photos/create_album.php中存在无限制文件上传漏洞。远程验证用户通过上传一个具有可执行扩展名的文件，并通过对Member_images/的文件提交一个直接请求来访问该文件，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6367
- https://cxsecurity.com/issue/WLB-2009030113
- https://cve.yack.one/vendors/socialgroupie
- https://devhub.checkmarx.com/cve-details/cve-2008-6367/
- https://forums.azcwr.org/post.php?p=FyKIhUusJ9
