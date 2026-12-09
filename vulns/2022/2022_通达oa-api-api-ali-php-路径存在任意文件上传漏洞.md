---
title: 通达OA /api/api.ali.php 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 通达
product: 通达OA
published: '2022-12-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xAn0Iou84lzfJ_nMM29Alvwc2w2Gv8ESrJKeYhxScRHrpq9htnjja-lqbVfb0WcA_XKBppx2tIJmweePYZ8HNUaFaAZYOc8Pz-iepFYfd6LPxmLv6c6rNy4
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%80%9A%E8%BE%BEOA-v11.8-api.ali.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.8%20api.ali.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://www.cnblogs.com/hmesed/p/16195551.html
- https://www.hackjie.com/docs/3313.html
- https://www.ddpoc.com/DVB-2024-6899.html
- https://cn-sec.com/archives/1318769.html
- https://stack.chaitin.com/techblog/detail/212
- https://developer.aliyun.com/article/1220958
---

# 通达OA /api/api.ali.php 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xAn0Iou84lzfJ_nMM29Alvwc2w2Gv8ESrJKeYhxScRHrpq9htnjja-lqbVfb0WcA_XKBppx2tIJmweePYZ8HNUaFaAZYOc8Pz-iepFYfd6LPxmLv6c6rNy4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：通达OA
- **收录日期**：2022-12-30
- **PoC 状态**：Not yet public

## 描述

通达OA v11.8 api.ali.php 存在任意文件上传漏洞，攻击者通过漏可以上传恶意文件控制服务器

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%80%9A%E8%BE%BEOA-v11.8-api.ali.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.8%20api.ali.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://www.cnblogs.com/hmesed/p/16195551.html
- https://www.hackjie.com/docs/3313.html
- https://www.ddpoc.com/DVB-2024-6899.html
- https://cn-sec.com/archives/1318769.html
- https://stack.chaitin.com/techblog/detail/212
- https://developer.aliyun.com/article/1220958
