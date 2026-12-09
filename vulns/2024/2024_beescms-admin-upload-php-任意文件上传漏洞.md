---
title: BeesCMS /admin/upload.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: BEESCMS
published: '2024-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fY-gPlQzAiksF5E53bN8xmsfT13Vqv7GsllCRuDwN9yBESAHojjju9H6zAxPR6zBBHfqYCtdgl19nPIu_6v8JofU9anTrgokNC_BBkI
references:
- https://www.anquanke.com/post/id/98574
- https://blog.csdn.net/qq_43233085/article/details/104495802
- https://www.cnblogs.com/ichunqiu/p/7905483.html
- https://qkl.seebug.org/vuldb/ssvid-96409
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-31579
- http://chybeta.github.io/2017/11/14/BEECMS-v4-0-R-20160525-%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://qkl.seebug.org/vuldb/ssvid-96422
- https://github.com/source-trace/beescms/issues/6
- https://zone.ci/aliyun/ali_nonvd/255639.html
- https://www.hws.com/solution/BeesCMS.html
---

# BeesCMS /admin/upload.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fY-gPlQzAiksF5E53bN8xmsfT13Vqv7GsllCRuDwN9yBESAHojjju9H6zAxPR6zBBHfqYCtdgl19nPIu_6v8JofU9anTrgokNC_BBkI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：BEESCMS
- **收录日期**：2024-03-21
- **PoC 状态**：Not yet public

## 描述

beescms admin/upload.php 任意文件上传，可上传webshell获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.anquanke.com/post/id/98574
- https://blog.csdn.net/qq_43233085/article/details/104495802
- https://www.cnblogs.com/ichunqiu/p/7905483.html
- https://qkl.seebug.org/vuldb/ssvid-96409
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-31579
- http://chybeta.github.io/2017/11/14/BEECMS-v4-0-R-20160525-%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://qkl.seebug.org/vuldb/ssvid-96422
- https://github.com/source-trace/beescms/issues/6
- https://zone.ci/aliyun/ali_nonvd/255639.html
- https://www.hws.com/solution/BeesCMS.html
