---
title: 用友NC /ref.show.d 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2023-08-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9sMLlN1BaD5WsRL5GxxQOwDhirBKM7mOB-9ESNQnwGTXe6oid12OPHmyrXDF_qenCVBsCP69V3RVvJtnHOFc2GWgt1Nrnwb8iS6U
references:
- https://github.com/DSO-Lab/pocscan
- https://stack.chaitin.com/techblog/detail/180
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0117834
- https://download.xray.cool/vul/453vul.pdf
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
---

# 用友NC /ref.show.d 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9sMLlN1BaD5WsRL5GxxQOwDhirBKM7mOB-9ESNQnwGTXe6oid12OPHmyrXDF_qenCVBsCP69V3RVvJtnHOFc2GWgt1Nrnwb8iS6U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2023-08-20
- **PoC 状态**：Not yet public

## 描述

用友Ufida /hrss/ref.show.d 页面 refcode 参数过滤不严，攻击者可获取数据库信息和服务权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/DSO-Lab/pocscan
- https://stack.chaitin.com/techblog/detail/180
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0117834
- https://download.xray.cool/vul/453vul.pdf
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
