---
title: 万户 ezOFFICE 系统 fileUpload.controller 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,两高一弱
vendor: 万户
product: 万户ezOFFICE系统
published: '2025-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SMaPISv3UxeUYFaa66buKAWArIoKfhmcQadkA6jWGMgd9yy0CjbpCHXuDWUkXPI3ID9IRg7KQ4QLhLhIaDUfyUZ3I88-M08ZZ_PR8jcBYQ7MzTM94GVMetxv
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA-fileUpload.controller%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1322032.html
- https://www.ddpoc.com/DVB-2021-2624.html
- https://github.com/NET-Flowers/Wanhu-uploadfilecheck
- https://cn-sec.com/archives/3201657.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA-fileUpload.controller%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20smartUpload.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://s4e.io/tools/wanhu-oa-arbitrary-file-upload-scanner
---

# 万户 ezOFFICE 系统 fileUpload.controller 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SMaPISv3UxeUYFaa66buKAWArIoKfhmcQadkA6jWGMgd9yy0CjbpCHXuDWUkXPI3ID9IRg7KQ4QLhLhIaDUfyUZ3I88-M08ZZ_PR8jcBYQ7MzTM94GVMetxv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,两高一弱
- **影响产品**：万户ezOFFICE系统
- **收录日期**：2025-07-11
- **PoC 状态**：Not yet public

## 描述

OA ezoffice是北京万户互联科技有限公司的一款OA协同办公软件产品。万户 ezOFFICE 系统 fileUpload.controller 文件存在文件上传漏洞。攻击者可以不受限制地上传具有危险类型的文件，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA-fileUpload.controller%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1322032.html
- https://www.ddpoc.com/DVB-2021-2624.html
- https://github.com/NET-Flowers/Wanhu-uploadfilecheck
- https://cn-sec.com/archives/3201657.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA-fileUpload.controller%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20smartUpload.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://s4e.io/tools/wanhu-oa-arbitrary-file-upload-scanner
