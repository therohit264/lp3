// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

// Student-data smart contract using a structure, a dynamic array and fallback.
contract StudentData {
    struct Student {
        uint256 rollNo;
        string name;
        uint256 age;
        string course;
    }

    Student[] public students;

    event StudentAdded(uint256 indexed rollNo, string name);

    function addStudent(
        uint256 _rollNo,
        string memory _name,
        uint256 _age,
        string memory _course
    ) public {
        students.push(Student(_rollNo, _name, _age, _course));
        emit StudentAdded(_rollNo, _name);
    }

    function getStudent(uint256 _index)
        public
        view
        returns (uint256, string memory, uint256, string memory)
    {
        require(_index < students.length, "Student index does not exist");
        Student memory student = students[_index];
        return (student.rollNo, student.name, student.age, student.course);
    }

    function getStudentCount() public view returns (uint256) {
        return students.length;
    }

    // Used when the contract receives a call that matches no other function.
    // It is payable so the contract can receive test ETH during the lab.
    fallback() external payable {
    }
}
