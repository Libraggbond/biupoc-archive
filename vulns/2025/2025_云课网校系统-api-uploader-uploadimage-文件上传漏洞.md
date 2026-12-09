---
title: 云课网校系统 /api/uploader/uploadImage 文件上传漏洞
cve: ''
severity: 严重
type: AI,两高一弱2025,文件上传
vendor: ''
product: 云课网校系统
published: '2025-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4byBFis53NaGCLEGYx-fuxvZhmK_z3KRHZ8btW8_o60IJw9vj8Ku-eEsbny2bv07dPENwdJrsySjQUtZ4mvKl0akpYQkeqEKkPaxKvGvA8LmNpXQsBk
references:
- https://github.com/ibaiw/2024Hvv/blob/main/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9FuploadImage%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mvip.tophant.com/detail/1816025259300753408
- https://cn-sec.com/archives/2999796.html
- https://www.secevery.com/toBugInfo?id=1816377311482781698
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(DVB-2024-6594).md
- https://www.ddpoc.com/DVB-2024-6594.html
- https://github.com/ibaiw/2024Hvv
- https://hcnote.cn/2024/07/23/11244.html
- https://wiki.shikangsi.com/list/all/?page=75
- https://www.wwlib.cn/index.php/artread/artid/14894.html
---

# 云课网校系统 /api/uploader/uploadImage 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4byBFis53NaGCLEGYx-fuxvZhmK_z3KRHZ8btW8_o60IJw9vj8Ku-eEsbny2bv07dPENwdJrsySjQUtZ4mvKl0akpYQkeqEKkPaxKvGvA8LmNpXQsBk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,两高一弱2025,文件上传
- **影响产品**：云课网校系统
- **收录日期**：2025-07-22
- **PoC 状态**：Not yet public

## 描述

云课网校系统是一款在线教育平台。该系统的 /api/uploader/uploadImage 接口存在文件上传漏洞，攻击者可以通过上传特制的PHP文件，执行恶意代码，可能导致服务器被完全控制、敏感数据泄露以及系统服务中断等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2024Hvv/blob/main/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9FuploadImage%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mvip.tophant.com/detail/1816025259300753408
- https://cn-sec.com/archives/2999796.html
- https://www.secevery.com/toBugInfo?id=1816377311482781698
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F/%E4%BA%91%E8%AF%BE%E7%BD%91%E6%A0%A1%E7%B3%BB%E7%BB%9F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(DVB-2024-6594).md
- https://www.ddpoc.com/DVB-2024-6594.html
- https://github.com/ibaiw/2024Hvv
- https://hcnote.cn/2024/07/23/11244.html
- https://wiki.shikangsi.com/list/all/?page=75
- https://www.wwlib.cn/index.php/artread/artid/14894.html
