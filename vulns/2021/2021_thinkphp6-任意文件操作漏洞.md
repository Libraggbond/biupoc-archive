---
title: ThinkPHP6 任意文件操作漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: php
product: PHP
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uZv_jq0PkZREom5sYyXW56N4ufOIm7ecuyIQNAYr-u7ZIghtV_MA4sI2D3dMwrr0Exj1vphehdq77afbjw
references:
- https://github.com/Loneyers/ThinkPHP6_Anyfile_operation_write
- https://sueisok.github.io/blog/thinkphp6.0/
- https://blog.csdn.net/weixin_53090346/article/details/126198201
- https://zhuanlan.zhihu.com/p/104473609
- https://www.aliyun.com/notice/116315
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Thinkphp/Thinkphp%206.x%20%E6%BC%8F%E6%B4%9E/Thinkphp%206.1%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%88%9B%E5%BB%BA%26%E5%88%A0%E9%99%A4%E6%BC%8F%E6%B4%9E/
- https://guokeya.github.io/post/gmCesqdBk/
- https://www.cnblogs.com/Litsasuk/articles/18399299
- https://cloud.tencent.com/developer/article/1610604
- https://blog.csdn.net/scrawman/article/details/121593445
- https://j0k3r.top/2020/03/02/ThinkPHP_v6.0.0_ArbitraryFileWriting/
- https://www.anquanke.com/post/id/257485
- https://community.f5.com/kb/technicalarticles/thinkphp-6-0-0---6-0-1-arbitrary-file-write-vulnerability/281591
- https://b3logfile.com/pdf/article/1579965339516.pdf
---

# ThinkPHP6 任意文件操作漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uZv_jq0PkZREom5sYyXW56N4ufOIm7ecuyIQNAYr-u7ZIghtV_MA4sI2D3dMwrr0Exj1vphehdq77afbjw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：PHP
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

ThinkPHP是一个快速、兼容而且简单的轻量级国产PHP开发框架。2020年1月10日，ThinkPHP团队发布一个补丁更新，修复了一处由不安全的SessionId导致的任意文件操作漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Loneyers/ThinkPHP6_Anyfile_operation_write
- https://sueisok.github.io/blog/thinkphp6.0/
- https://blog.csdn.net/weixin_53090346/article/details/126198201
- https://zhuanlan.zhihu.com/p/104473609
- https://www.aliyun.com/notice/116315
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Thinkphp/Thinkphp%206.x%20%E6%BC%8F%E6%B4%9E/Thinkphp%206.1%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%88%9B%E5%BB%BA%26%E5%88%A0%E9%99%A4%E6%BC%8F%E6%B4%9E/
- https://guokeya.github.io/post/gmCesqdBk/
- https://www.cnblogs.com/Litsasuk/articles/18399299
- https://cloud.tencent.com/developer/article/1610604
- https://blog.csdn.net/scrawman/article/details/121593445
- https://j0k3r.top/2020/03/02/ThinkPHP_v6.0.0_ArbitraryFileWriting/
- https://www.anquanke.com/post/id/257485
- https://community.f5.com/kb/technicalarticles/thinkphp-6-0-0---6-0-1-arbitrary-file-write-vulnerability/281591
- https://b3logfile.com/pdf/article/1579965339516.pdf
