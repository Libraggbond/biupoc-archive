---
title: LiveBOS /feed/UploadFile.do;.js.jsp 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2024,两高一弱
vendor: ''
product: LiveBOS
published: '2024-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EYZQA7qdox7MmqiEwxSESO649Y91NT3DE35n1NTzeLnw4368al27cmwQAK-1r3rV4PvTjCl-lHHTbWTFIlJESGh1CmCKVya51aZ_mz6Z
references:
- https://github.com/advisories/GHSA-5p2v-2qqh-mrwm
- https://www.vulncheck.com/advisories/livebos-uploadfile-arbitrary-file-upload
- https://nvd.nist.gov/vuln/detail/CVE-2024-13981
- https://cn-sec.com/archives/3041179.html
- https://cn-sec.com/archives/3026375.html
- https://cn-sec.com/archives/3037639.html
- https://cloud.tencent.com/developer/article/2443507
- https://blog.csdn.net/weixin_53009585/article/details/140853891
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/livebos/livebos-uploadfile-fileupload.yaml
- https://github.com/folio2008/POC_wy876/blob/main/LiveBOS/%E7%81%B5%E5%8A%A8%E4%B8%9A%E5%8A%A1%E6%9E%B6%E6%9E%84%E5%B9%B3%E5%8F%B0(LiveBOS)%E7%B3%BB%E7%BB%9FUploadFile.do%E6%8E%A5%E5%8F%A3%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2023-21708).md
- https://www.apexsoft.com.cn/platform/index.html
- https://github.com/ATonysan/poc-exp/blob/main/LiveBos_UploadFile_ArbiraryFileUpload.py
- https://avd.aquasec.com/nvd/2024/cve-2024-13981/
- https://cve.org/CVERecord?id=CVE-2024-13981
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-34940
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%81%B5%E5%8A%A8%E4%B8%9A%E5%8A%A1%E6%9E%B6%E6%9E%84%E5%B9%B3%E5%8F%B0(LiveBOS)%E7%B3%BB%E7%BB%9FUploadFile.do%E6%8E%A5%E5%8F%A3%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2023-21708).md
- https://github.com/Sec-Fork/POC-20241008/blob/main/LiveBOS/%E7%81%B5%E5%8A%A8%E4%B8%9A%E5%8A%A1%E6%9E%B6%E6%9E%84%E5%B9%B3%E5%8F%B0(LiveBOS)%E7%B3%BB%E7%BB%9FUploadFile.do%E6%8E%A5%E5%8F%A3%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2023-21708).md
- https://github.com/YZX100/LiveBOS
- https://github.com/Nriver/wy876-POC/blob/main/LiveBOS/%E7%81%B5%E5%8A%A8%E4%B8%9A%E5%8A%A1%E6%9E%B6%E6%9E%84%E5%B9%B3%E5%8F%B0(LiveBOS)%E7%B3%BB%E7%BB%9FUploadFile.do%E6%8E%A5%E5%8F%A3%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2023-21708).md
---

# LiveBOS /feed/UploadFile.do;.js.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EYZQA7qdox7MmqiEwxSESO649Y91NT3DE35n1NTzeLnw4368al27cmwQAK-1r3rV4PvTjCl-lHHTbWTFIlJESGh1CmCKVya51aZ_mz6Z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2024,两高一弱
- **影响产品**：LiveBOS
- **收录日期**：2024-08-05
- **PoC 状态**：Not yet public

## 描述

顶点LiveBOS灵动业务架构平台（简称：LiveBOS）是创新一代的面向管理应用的运行支撑软件平台及其快速开发工具。平台可用图形化的方法进行对象、流程、报表、门户定义，形成可定义、可集成、易于修改的业务逻辑。在LiveBOS支持下，管理软件实现可以完全的”业务驱动，用户导向”的软件开发模式，并实现”应您所需，随时而变”的应用。UploadFile.do 接口存在任意文件上传漏洞，允许攻击者上传恶意文件，进而执行代码、窃取数据或控制受影响的系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-5p2v-2qqh-mrwm
- https://www.vulncheck.com/advisories/livebos-uploadfile-arbitrary-file-upload
- https://nvd.nist.gov/vuln/detail/CVE-2024-13981
- https://cn-sec.com/archives/3041179.html
- https://cn-sec.com/archives/3026375.html
- https://cn-sec.com/archives/3037639.html
- https://cloud.tencent.com/developer/article/2443507
- https://blog.csdn.net/weixin_53009585/article/details/140853891
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/livebos/livebos-uploadfile-fileupload.yaml
- https://github.com/folio2008/POC_wy876/blob/main/LiveBOS/%E7%81%B5%E5%8A%A8%E4%B8%9A%E5%8A%A1%E6%9E%B6%E6%9E%84%E5%B9%B3%E5%8F%B0(LiveBOS)%E7%B3%BB%E7%BB%9FUploadFile.do%E6%8E%A5%E5%8F%A3%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2023-21708).md
- https://www.apexsoft.com.cn/platform/index.html
- https://github.com/ATonysan/poc-exp/blob/main/LiveBos_UploadFile_ArbiraryFileUpload.py
- https://avd.aquasec.com/nvd/2024/cve-2024-13981/
- https://cve.org/CVERecord?id=CVE-2024-13981
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-34940
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%81%B5%E5%8A%A8%E4%B8%9A%E5%8A%A1%E6%9E%B6%E6%9E%84%E5%B9%B3%E5%8F%B0(LiveBOS)%E7%B3%BB%E7%BB%9FUploadFile.do%E6%8E%A5%E5%8F%A3%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2023-21708).md
- https://github.com/Sec-Fork/POC-20241008/blob/main/LiveBOS/%E7%81%B5%E5%8A%A8%E4%B8%9A%E5%8A%A1%E6%9E%B6%E6%9E%84%E5%B9%B3%E5%8F%B0(LiveBOS)%E7%B3%BB%E7%BB%9FUploadFile.do%E6%8E%A5%E5%8F%A3%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2023-21708).md
- https://github.com/YZX100/LiveBOS
- https://github.com/Nriver/wy876-POC/blob/main/LiveBOS/%E7%81%B5%E5%8A%A8%E4%B8%9A%E5%8A%A1%E6%9E%B6%E6%9E%84%E5%B9%B3%E5%8F%B0(LiveBOS)%E7%B3%BB%E7%BB%9FUploadFile.do%E6%8E%A5%E5%8F%A3%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2023-21708).md
