---
title: 'vmware-detect: Vmware Vcenter - Build Version'
cve: ''
severity: 低危
type: ''
vendor: vmware
product: Vmware Vcenter
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/vmware-detect.yaml
biupoc_url: https://poc.biu.life/ti/C3InbNc_Q-oNmB9xyY7kYrMBfalWuTuIlEUkJhhBkLkjgWSu0rvoLK6iGgn3TAdSYrZrm1DcGwKxFLEN28C92zE
references:
- https://knowledge.broadcom.com/external/article/326316/build-numbers-and-versions-of-vmware-vce.html
- https://www.virten.net/vmware/vcenter-release-and-build-number-history/
- https://www.dell.com/support/kbdoc/en-us/000205675/how-to-find-the-build-number-of-a-vcenter-server
- https://knowledge.broadcom.com/external/article/345263/determining-the-build-number-of-vmware-e.html
- https://vinfrastructure.it/2025/07/vmware-vcenter-build-numbers-and-versions-2025/
- https://mikewire.com/2023/10/09/check-and-verify-version-release-date-and-build-number-of-vmware-vcenter-vmware-esxi-and-vmware-tools/
- https://vpxd.dc5.cz/index.php/2024/08/14/easily-identify-your-vcenter-version-and-update-needs-with-powershell-get-vcenterversion/
- https://livevirtually.net/2014/08/12/how-do-i-determine-what-esxi-and-vcenter-builds-i-am-running/
---

# vmware-detect: Vmware Vcenter - Build Version

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C3InbNc_Q-oNmB9xyY7kYrMBfalWuTuIlEUkJhhBkLkjgWSu0rvoLK6iGgn3TAdSYrZrm1DcGwKxFLEN28C92zE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Vmware Vcenter
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

通过调用 VMWare Sphere 组件的 SOAP API，可以获取其版本信息。hunter: app.name="VMWare vSphere Information Page"

## PoC

```yaml
id: vmware-detect

info:
  name: Vmware Vcenter - Build Version
  author: zan8in
  severity: info
  verified: true
  description: |-
    通过调用 VMWare Sphere 组件的 SOAP API，可以获取其版本信息。
    hunter: app.name="VMWare vSphere Information Page"
  tags: vmware,vmware-vcenter,build-version
  created: 2023/11/13

rules:
  r0:
    request:
      method: POST
      path: /sdk
      body: |
        <?xml version="1.0" encoding="UTF-8"?>
        <soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
           <soap:Header>
              <operationID>00000001-00000001</operationID>
           </soap:Header>
           <soap:Body>
              <RetrieveServiceContent xmlns="urn:internalvim25">
                 <_this xsi:type="ManagedObjectReference" type="ServiceInstance">ServiceInstance</_this>
              </RetrieveServiceContent>
           </soap:Body>
        </soap:Envelope>
    expression: |
      response.status == 200 && 
      response.body.bcontains(b"VMware vCenter Server") && 
      response.body.bcontains(b"<build>") &&
      response.body.bcontains(b"<version>")
    extractors:
      - type: regex
        extractor:
          ext1: '"<version>(?P<version>.*?)</version>".bsubmatch(response.raw)'
          version: ext1["version"]
expression: r0()
```

独立文件：[`pocs/2025/2025_vmware-detect-vmware-vcenter-build-version.yaml`](../../pocs/2025/2025_vmware-detect-vmware-vcenter-build-version.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/vmware-detect.yaml
- https://knowledge.broadcom.com/external/article/326316/build-numbers-and-versions-of-vmware-vce.html
- https://www.virten.net/vmware/vcenter-release-and-build-number-history/
- https://www.dell.com/support/kbdoc/en-us/000205675/how-to-find-the-build-number-of-a-vcenter-server
- https://knowledge.broadcom.com/external/article/345263/determining-the-build-number-of-vmware-e.html
- https://vinfrastructure.it/2025/07/vmware-vcenter-build-numbers-and-versions-2025/
- https://mikewire.com/2023/10/09/check-and-verify-version-release-date-and-build-number-of-vmware-vcenter-vmware-esxi-and-vmware-tools/
- https://vpxd.dc5.cz/index.php/2024/08/14/easily-identify-your-vcenter-version-and-update-needs-with-powershell-get-vcenterversion/
- https://livevirtually.net/2014/08/12/how-do-i-determine-what-esxi-and-vcenter-builds-i-am-running/
