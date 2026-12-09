---
title: 用友U8 Cloud /service/FileManageServlet 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 用友
product: 用友U8 Cloud
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ELGj8Ht_V8-gqwr6rkx5OgVoUbIBeRocABfJUpPSC8kNOfya32UwTUdFLw0luk0o-vet-ruRoDOpePxJre_xGMBM2xENCepijplXzmaTErBWP92lsQ
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E6%8E%A5%E5%8F%A3FileServlet%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2622392.html
- https://stack.chaitin.com/vuldb/detail/128aca6c-1f29-42ff-a970-f1670ab3ab08
- https://opc.csdn.net/696e00b1437a6b403369402a.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E6%8E%A5%E5%8F%A3FileManageServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/jswz/yonyou-u8cloud-console-loadRes-fileread.html
- https://cn-sec.com/archives/2619571.html
---

# 用友U8 Cloud /service/FileManageServlet 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ELGj8Ht_V8-gqwr6rkx5OgVoUbIBeRocABfJUpPSC8kNOfya32UwTUdFLw0luk0o-vet-ruRoDOpePxJre_xGMBM2xENCepijplXzmaTErBWP92lsQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：用友U8 Cloud
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud系统的FileManageServlet存在文件读取漏洞，攻击者通过构造特定的序列化数据，可读取服务器上的敏感文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E6%8E%A5%E5%8F%A3FileServlet%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2622392.html
- https://stack.chaitin.com/vuldb/detail/128aca6c-1f29-42ff-a970-f1670ab3ab08
- https://opc.csdn.net/696e00b1437a6b403369402a.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E6%8E%A5%E5%8F%A3FileManageServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/jswz/yonyou-u8cloud-console-loadRes-fileread.html
- https://cn-sec.com/archives/2619571.html
