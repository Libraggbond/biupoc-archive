---
title: 通达OA /im/upload.php 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: tongda2000
product: Tongda OA
published: '2023-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/p7zoGIlQAc83u0_jp6zH94_psO1doTQ2uFxojvIb6wqxNPuWAE3Ho_dW43pZ1kRzFcSrn3uDABafAnyGj7TwmMgH4cXoNeR-Vx6c-fyyJRPqs3piI6WF
references:
- https://www.cnblogs.com/yuzly/p/13607055.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%80%9A%E8%BE%BEOA-v11.2-upload.php-%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.anquanke.com/post/id/201174
- https://forum.90sec.com/t/topic/915
- https://blog.mo60.cn/index.php/archives/239.html
- https://cloud.tencent.com/developer/article/1937632
- https://developer.aliyun.com/article/1220958
- https://www.cnblogs.com/ArcherCY/p/17933295.html
- https://lanvnal.com/2020/03/31/tong-da-oa-ren-yi-wen-jian-shang-chuan-wen-jian-bao-han/
- https://nosec.org/m/share/4340.html
- https://y4er.com/posts/tongda-oa-rce/
- https://vulsee.com/archives/vulsee_2020/0331_10964.html
- https://forum.90sec.com/t/topic/883
- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.2%20upload.php%20%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
---

# 通达OA /im/upload.php 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p7zoGIlQAc83u0_jp6zH94_psO1doTQ2uFxojvIb6wqxNPuWAE3Ho_dW43pZ1kRzFcSrn3uDABafAnyGj7TwmMgH4cXoNeR-Vx6c-fyyJRPqs3piI6WF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：Tongda OA
- **收录日期**：2023-03-22
- **PoC 状态**：Not yet public

## 描述

通达oa办公系统为您提供移动办公，微信办公，协同办公，流程管理，信息门户，知识管理，任务项目，系统集成，费控管理等，全面提高工作效率。 通达oa办公系统存在任意文件上传漏洞，并且可配合文件包含导致任意代码执行，攻击者可在服务器端执行任意代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/yuzly/p/13607055.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%80%9A%E8%BE%BEOA-v11.2-upload.php-%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.anquanke.com/post/id/201174
- https://forum.90sec.com/t/topic/915
- https://blog.mo60.cn/index.php/archives/239.html
- https://cloud.tencent.com/developer/article/1937632
- https://developer.aliyun.com/article/1220958
- https://www.cnblogs.com/ArcherCY/p/17933295.html
- https://lanvnal.com/2020/03/31/tong-da-oa-ren-yi-wen-jian-shang-chuan-wen-jian-bao-han/
- https://nosec.org/m/share/4340.html
- https://y4er.com/posts/tongda-oa-rce/
- https://vulsee.com/archives/vulsee_2020/0331_10964.html
- https://forum.90sec.com/t/topic/883
- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.2%20upload.php%20%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
