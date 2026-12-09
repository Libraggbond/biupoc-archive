---
title: 用友NC /uapjs/jsinvoke 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友NC
published: '2023-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wiaWs1imGUbIziK_3iNgLbJiMhMFzilLOjimy5eS7hX_ZkzURJAVuiZdnOSlFRWuqnyIZwH9duURP0kWHvhpbrEn_jlh5CUraxZDAaNWzXu-kdv_IC-1Ig
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-jsinvoke-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17685176.html
- https://stack.chaitin.com/vuldb/detail/a4b6d075-63f4-4e5b-a439-94642f54263a
- https://www.snakin.top/posts/yongyounc65/
- https://bbs.decoyit.com/thread-587-1-1.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E7%94%A8%E5%8F%8B%20NC%20Cloud%20jsinvoke%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/spmonkey/p/17550315.html
- https://cn-sec.com/archives/2215240.html
- https://rivers.chaitin.cn/vuldb/a4b6d075-63f4-4e5b-a439-94642f54263a
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
---

# 用友NC /uapjs/jsinvoke 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wiaWs1imGUbIziK_3iNgLbJiMhMFzilLOjimy5eS7hX_ZkzURJAVuiZdnOSlFRWuqnyIZwH9duURP0kWHvhpbrEn_jlh5CUraxZDAaNWzXu-kdv_IC-1Ig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友NC
- **收录日期**：2023-05-15
- **PoC 状态**：Not yet public

## 描述

通过jsinvoke接口可以执行Java表达式和文件上传操作，进一步利用可导致RCE漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-jsinvoke-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17685176.html
- https://stack.chaitin.com/vuldb/detail/a4b6d075-63f4-4e5b-a439-94642f54263a
- https://www.snakin.top/posts/yongyounc65/
- https://bbs.decoyit.com/thread-587-1-1.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E7%94%A8%E5%8F%8B%20NC%20Cloud%20jsinvoke%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/spmonkey/p/17550315.html
- https://cn-sec.com/archives/2215240.html
- https://rivers.chaitin.cn/vuldb/a4b6d075-63f4-4e5b-a439-94642f54263a
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
